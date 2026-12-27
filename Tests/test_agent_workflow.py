from app.schemas.agent_input import AgentInput
from app.agent.workflow import run_agent


def make_input(
    confidence=0.90,
    quality=True,
    relevance=0.85,
    user_question=None,
):
    return AgentInput(
        scan_id="scan-001",
        farm_id="farm-001",
        crop="tomato",
        growth_stage="flowering",
        cv_result={
            "quality_passed": quality,
            "quality_issue": None if quality else "Blurry image",
            "crop": "tomato",
            "predictions": [
                {
                    "label": "Early Blight",
                    "category": "fungal",
                    "confidence": confidence,
                    "bbox": [10, 20, 100, 120],
                }
            ],
        },
        rag_result={
            "passages": [
                {
                    "chunk_id": "chunk-001",
                    "text": (
                        "Reference material discussing tomato Early Blight, "
                        "disease identification, and agricultural evidence."
                    ),
                    "source_title": "Crop Disease Guide",
                    "source_url": "https://example.com/guide",
                    "relevance_score": relevance,
                }
            ]
        },
        weather={
            "temperature_c": 24.0,
            "humidity_percent": 65.0,
            "rainfall_probability": 30.0,
            "source": "Test weather data",
        },
        user_question=user_question,
    )


# 1. Valid input returns a preliminary assessment
def test_agent_returns_preliminary_assessment():
    result = run_agent(make_input())

    assert result.status == "preliminary"
    assert result.diagnosis == "Early Blight"
    assert result.confidence == 0.90
    assert result.scan_id == "scan-001"


# 2. Bad image requires rescan
def test_agent_requests_rescan_for_bad_image():
    result = run_agent(make_input(quality=False))

    assert result.status == "rescan_required"
    assert result.diagnosis is None


# 3. Low confidence requires expert review
def test_agent_escalates_low_confidence():
    result = run_agent(make_input(confidence=0.40))

    assert result.status == "review"
    assert result.needs_expert_review is True


# 4. Insufficient evidence blocks assessment
def test_agent_rejects_insufficient_evidence():
    result = run_agent(make_input(relevance=0.20))

    assert result.status == "insufficient_evidence"
    assert result.diagnosis is None


# 5. LangGraph workflow is correctly invoked
def test_agent_uses_langgraph():
    from app.agent.workflow import agricultural_agent

    result = agricultural_agent.invoke(
        {
            "input_data": make_input(),
            "guardrail_result": None,
            "output": None,
        }
    )

    assert result["output"].status == "preliminary"
    assert result["guardrail_result"].decision == "allow"


# 6. Assessment includes a warning and source information
def test_agent_includes_sources_and_warning():
    result = run_agent(make_input())

    assert len(result.sources) > 0
    assert "Crop Disease Guide" in result.sources[0]
    assert result.warning is not None
    assert "preliminary assessment" in result.warning.lower()


# 7. Expert review gives a clear explanation
def test_agent_expert_review_explains_next_step():
    result = run_agent(make_input(confidence=0.40))

    assert result.needs_expert_review is True
    assert "expert" in result.explanation.lower()
    assert result.warning is not None


# 8. LLM failure safely falls back to basic assessment
def test_agent_handles_llm_failure(monkeypatch):
    import app.service.ollama_service as ollama_service

    def fake_llm(**kwargs):
        raise RuntimeError("Test model failure")

    monkeypatch.setattr(
        ollama_service,
        "ask_agricultural_ai",
        fake_llm,
    )

    monkeypatch.setenv("AGENT_USE_LLM", "true")

    result = run_agent(make_input())

    assert result.status == "preliminary"
    assert result.diagnosis == "Early Blight"
    assert "unavailable" in result.warning.lower()


# 9. Farmer question is passed to the LLM
def test_agent_passes_farmer_question_to_llm(monkeypatch):
    import app.service.ollama_service as ollama_service

    captured = {}

    def fake_llm(**kwargs):
        captured.update(kwargs)
        return "This is a preliminary evidence-based answer."

    monkeypatch.setattr(
        ollama_service,
        "ask_agricultural_ai",
        fake_llm,
    )

    monkeypatch.setenv("AGENT_USE_LLM", "true")

    question = "What information should I check about my tomato crop?"

    result = run_agent(make_input(user_question=question))

    assert captured["user_question"] == question
    assert "preliminary evidence-based answer" in result.explanation


# 10. LLM assessment still includes a safety warning
def test_agent_keeps_safety_warning_when_llm_succeeds(monkeypatch):
    import app.service.ollama_service as ollama_service

    def fake_llm(**kwargs):
        return "A preliminary crop assessment based on supplied evidence."

    monkeypatch.setattr(
        ollama_service,
        "ask_agricultural_ai",
        fake_llm,
    )

    monkeypatch.setenv("AGENT_USE_LLM", "true")

    result = run_agent(make_input())

    assert result.status == "preliminary"
    assert result.warning is not None
    assert "not a confirmed diagnosis" in result.warning.lower()