
from app.schemas.agent_input import AgentInput


def test_valid_agent_input():
    data = {
        "scan_id": "scan_001",
        "farm_id": "farm_001",
        "crop": "tomato",
        "growth_stage": "flowering",
        "cv_result": {
            "quality_passed": True,
            "crop": "tomato",
            "predictions": [
                {
                    "label": "Early Blight",
                    "category": "fungal",
                    "confidence": 0.89,
                    "bbox": [120, 85, 340, 290]
                }
            ]
        },
        "rag_result": {
            "passages": [
                {
                    "chunk_id": "doc_14_p3",
                    "text": "Verified agricultural guidance.",
                    "source_title": "Extension Guide",
                    "source_url": "https://example.org/guide",
                    "relevance_score": 0.92
                }
            ]
        },
        "weather": {
            "temperature_c": 24,
            "humidity_percent": 78,
            "rainfall_probability": 65
        }
    }

    agent_input = AgentInput(**data)

    assert agent_input.crop == "tomato"
    assert agent_input.cv_result.predictions[0].confidence == 0.89
    assert agent_input.rag_result.passages[0].chunk_id == "doc_14_p3"
    assert agent_input.weather.humidity_percent == 78
