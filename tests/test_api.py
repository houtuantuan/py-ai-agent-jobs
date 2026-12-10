from fastapi.testclient import TestClient
from main import app
from unittest.mock import AsyncMock, patch
from models.job import JobAnalysis

client = TestClient(app)

def test_analyze_invalid_description():
    response = client.post("/jobs/analyze", json={"description": "test"})
    assert response.status_code == 422  # Unprocessable Entity for invalid input
    data = response.json()

    assert data["detail"][0]["type"] == "string_too_short"
    
def test_analyze_success():
    fake_analysis = JobAnalysis(
        skills=["Python", "FastAPI"],
        bonus_skills=[],
        experience_level=None,
        minimum_years=None,
        summary="Python developer role."
    )

    with patch(
        "routes.jobs.analyze_job",
        new_callable=AsyncMock
    ) as mock_analyze:

        mock_analyze.return_value = fake_analysis

        response = client.post(
            "/jobs/analyze",
            json={
                "description": "We need a Python developer with FastAPI experience."
            }
        )

    assert response.status_code == 200
    assert response.json()["skills"] == ["Python", "FastAPI"]    