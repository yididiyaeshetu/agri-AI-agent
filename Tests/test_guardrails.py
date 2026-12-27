
from app.schemas.cv_input import CVResult
from app.schemas.rag_input import RAGResult
from app.guardrails.guardrails import check_guardrails


def make_cv(confidence=0.90, quality=True):
    return CVResult(
        quality_passed=quality,
        quality_issue=None if quality else "Blurry image",
        crop="tomato",
        predictions=[
            {
                "label": "Early Blight",
                "category": "fungal",
                "confidence": confidence,
                "bbox": [10, 20, 100, 120],
            }
        ],
    )


def make_rag(relevance=0.85):
    return RAGResult(
        passages=[
            {
                "chunk_id": "chunk-1",
                "text": "Agricultural information about early blight.",
                "source_title": "Crop Disease Guide",
                "source_url": "https://example.com/guide",
                "relevance_score": relevance,
            }
        ]
    )


def test_allow_valid_inputs():
    result = check_guardrails(make_cv(), make_rag())
    assert result.decision == "allow"


def test_request_rescan_for_bad_image():
    result = check_guardrails(
        make_cv(quality=False),
        make_rag(),
    )
    assert result.decision == "request_rescan"


def test_expert_review_for_low_confidence():
    result = check_guardrails(
        make_cv(confidence=0.40),
        make_rag(),
    )
    assert result.decision == "expert_review"


def test_insufficient_evidence():
    result = check_guardrails(
        make_cv(),
        make_rag(relevance=0.20),
    )
    assert result.decision == "insufficient_evidence"


def test_chemical_question_requires_review():
    result = check_guardrails(
        make_cv(),
        make_rag(),
        user_question="How much pesticide should I use?",
    )
    assert result.decision == "expert_review"
