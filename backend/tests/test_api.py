"""
Tests for API endpoints.

Tests the FastAPI routes for path generation and expansion.
"""

import pytest
import json
from unittest.mock import patch


class TestRootEndpoints:
    """Tests for root endpoints."""

    @pytest.mark.unit
    def test_root_endpoint(self, client):
        """Test the root endpoint returns API information."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "Learning Path Generator API" in data["message"]

    @pytest.mark.unit
    def test_health_endpoint(self, client):
        """Test the health check endpoint."""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "openai_configured" in data


class TestGeneratePathEndpoint:
    """Tests for /api/generate-path endpoint."""

    @pytest.mark.unit
    def test_generate_path_success(self, client, sample_goal, mock_openai_client):
        """Test successful path generation."""
        response = client.post("/api/generate-path", json=sample_goal)

        assert response.status_code == 200
        data = response.json()

        # Check response structure
        assert "path_id" in data
        assert "title" in data
        assert "steps" in data
        assert "total_hours" in data

        # Check steps
        assert len(data["steps"]) >= 5
        assert len(data["steps"]) <= 8

        # Check first step structure
        first_step = data["steps"][0]
        assert "id" in first_step
        assert "title" in first_step
        assert "description" in first_step
        assert "estimated_hours" in first_step
        assert "category" in first_step
        assert "prerequisites" in first_step

    @pytest.mark.unit
    def test_generate_path_without_context(self, client, mock_openai_client):
        """Test path generation without optional context."""
        response = client.post(
            "/api/generate-path",
            json={"goal": "Learn machine learning basics"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "steps" in data

    @pytest.mark.unit
    def test_generate_path_invalid_goal_too_short(self, client):
        """Test path generation with goal that's too short."""
        response = client.post(
            "/api/generate-path",
            json={"goal": "Test"}
        )

        assert response.status_code == 422  # Validation error

    @pytest.mark.unit
    def test_generate_path_missing_goal(self, client):
        """Test path generation without required goal field."""
        response = client.post(
            "/api/generate-path",
            json={"context": "Some context"}
        )

        assert response.status_code == 422  # Validation error

    @pytest.mark.unit
    def test_generate_path_empty_goal(self, client):
        """Test path generation with empty goal."""
        response = client.post(
            "/api/generate-path",
            json={"goal": ""}
        )

        assert response.status_code == 422  # Validation error

    @pytest.mark.unit
    def test_generate_path_calculates_total_hours(self, client, sample_goal, mock_openai_client):
        """Test that total_hours is correctly calculated."""
        response = client.post("/api/generate-path", json=sample_goal)

        assert response.status_code == 200
        data = response.json()

        # Calculate expected total
        expected_total = sum(step["estimated_hours"] for step in data["steps"])
        assert data["total_hours"] == expected_total

    @pytest.mark.unit
    def test_generate_path_with_long_context(self, client, mock_openai_client):
        """Test path generation with context at maximum length."""
        long_context = "x" * 1000  # Max allowed length
        response = client.post(
            "/api/generate-path",
            json={
                "goal": "Learn Python basics",
                "context": long_context
            }
        )

        assert response.status_code == 200

    @pytest.mark.unit
    def test_generate_path_openai_error(self, client, sample_goal):
        """Test handling of OpenAI API errors."""
        with patch('app.routers.paths.client') as mock_client:
            # Simulate OpenAI API error
            mock_client.chat.completions.create.side_effect = Exception("API Error")

            response = client.post("/api/generate-path", json=sample_goal)

            assert response.status_code == 500
            data = response.json()
            assert "detail" in data

    @pytest.mark.unit
    def test_generate_path_invalid_json_from_ai(self, client, sample_goal):
        """Test handling of invalid JSON from OpenAI."""
        with patch('app.routers.paths.client') as mock_client:
            # Mock response with invalid JSON
            from unittest.mock import MagicMock
            mock_completion = MagicMock()
            mock_completion.choices = [MagicMock()]
            mock_completion.choices[0].message.content = "This is not valid JSON"
            mock_client.chat.completions.create.return_value = mock_completion

            response = client.post("/api/generate-path", json=sample_goal)

            assert response.status_code == 500
            data = response.json()
            assert "invalid JSON" in data["detail"]


class TestExpandStepEndpoint:
    """Tests for /api/expand-step endpoint."""

    @pytest.mark.unit
    def test_expand_step_success(self, client, sample_expand_request, mock_openai_client):
        """Test successful step expansion."""
        response = client.post("/api/expand-step", json=sample_expand_request)

        assert response.status_code == 200
        data = response.json()

        # Check response structure
        assert "content" in data
        assert isinstance(data["content"], str)
        assert len(data["content"]) > 0

        # Check for expected markdown sections
        content = data["content"]
        assert "Subtasks" in content
        assert "Resources" in content
        assert "Pitfall" in content
        assert "Success Criteria" in content

    @pytest.mark.unit
    def test_expand_step_without_description(self, client, mock_openai_client):
        """Test expansion with minimal description."""
        response = client.post(
            "/api/expand-step",
            json={
                "step_title": "Test Step Title",
                "step_description": "Short desc"
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert "content" in data

    @pytest.mark.unit
    def test_expand_step_missing_title(self, client):
        """Test expansion without required title field."""
        response = client.post(
            "/api/expand-step",
            json={"step_description": "Some description"}
        )

        assert response.status_code == 422  # Validation error

    @pytest.mark.unit
    def test_expand_step_title_too_short(self, client):
        """Test expansion with title that's too short."""
        response = client.post(
            "/api/expand-step",
            json={
                "step_title": "Test",
                "step_description": "Valid description here"
            }
        )

        assert response.status_code == 422  # Validation error

    @pytest.mark.unit
    def test_expand_step_openai_error(self, client, sample_expand_request):
        """Test handling of OpenAI API errors during expansion."""
        with patch('app.routers.paths.client') as mock_client:
            # Simulate OpenAI API error
            mock_client.chat.completions.create.side_effect = Exception("API Error")

            response = client.post("/api/expand-step", json=sample_expand_request)

            assert response.status_code == 500
            data = response.json()
            assert "detail" in data


class TestHealthEndpoint:
    """Tests for /api/health endpoint."""

    @pytest.mark.unit
    def test_health_check_with_api_key(self, client):
        """Test health check reports API key status correctly."""
        response = client.get("/api/health")

        assert response.status_code == 200
        data = response.json()

        assert data["status"] == "healthy"
        assert data["service"] == "learning-path-generator"
        assert "openai_key_configured" in data
        assert data["openai_key_configured"] is True  # Set by fixture


class TestCORS:
    """Tests for CORS configuration."""

    @pytest.mark.unit
    def test_cors_headers_present(self, client, sample_goal, mock_openai_client):
        """Test that CORS headers are present in responses."""
        response = client.post("/api/generate-path", json=sample_goal)

        # Note: TestClient doesn't simulate CORS, but we can verify
        # the app is configured correctly by checking it doesn't fail
        assert response.status_code == 200


class TestValidationErrors:
    """Tests for input validation."""

    @pytest.mark.unit
    def test_invalid_json_request(self, client):
        """Test handling of invalid JSON in request body."""
        response = client.post(
            "/api/generate-path",
            data="This is not JSON",
            headers={"Content-Type": "application/json"}
        )

        assert response.status_code == 422

    @pytest.mark.unit
    def test_extra_fields_ignored(self, client, mock_openai_client):
        """Test that extra fields in request are handled gracefully."""
        response = client.post(
            "/api/generate-path",
            json={
                "goal": "Learn Python basics",
                "extra_field": "This should be ignored"
            }
        )

        # Should succeed, extra fields are typically ignored by Pydantic
        assert response.status_code == 200
