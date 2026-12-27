import pytest
from pydantic import ValidationError
from app.schemas.agent_output import AgentOutput


def test_valid_agent_output():
    result = AgentOutput(
        scan_id="scan-001",
        status="success",
        diagnosis="Early Blight",
        confidence=0.90,
        explanation="Possible fungal disease detected.",
        recommendations=["Monitor affected leaves."],
        sources=["Crop Disease Guide"],
        needs_expert_review=False,
    )

    assert result.diagnosis == "Early Blight"
    assert result.confidence == 0.90


def test_invalid_confidence():
    with pytest.raises(ValidationError):
        AgentOutput(
            scan_id="scan-001",
            status="success",
            confidence=1.5,
            explanation="Test explanation",
        )


def test_expert_review_output():
    result = AgentOutput(
        scan_id="scan-002",
        status="review",
        explanation="The diagnosis requires expert verification.",
        needs_expert_review=True,
    )

    assert result.needs_expert_review is True