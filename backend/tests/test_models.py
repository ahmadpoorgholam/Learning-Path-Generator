"""
Tests for Pydantic models.

Tests data validation, serialization, and model constraints.
"""

import pytest
from pydantic import ValidationError

from app.models import LearningGoal, Step, LearningPath, ExpandRequest, ExpandedContent


class TestLearningGoal:
    """Tests for LearningGoal model."""

    @pytest.mark.unit
    def test_valid_goal(self):
        """Test creating a valid learning goal."""
        goal = LearningGoal(
            goal="Learn Python for data analysis",
            context="I have basic programming knowledge"
        )
        assert goal.goal == "Learn Python for data analysis"
        assert goal.context == "I have basic programming knowledge"

    @pytest.mark.unit
    def test_goal_without_context(self):
        """Test creating goal without optional context."""
        goal = LearningGoal(goal="Learn React basics")
        assert goal.goal == "Learn React basics"
        assert goal.context is None

    @pytest.mark.unit
    def test_goal_too_short(self):
        """Test that goals shorter than 5 characters are rejected."""
        with pytest.raises(ValidationError):
            LearningGoal(goal="Test")

    @pytest.mark.unit
    def test_goal_too_long(self):
        """Test that goals longer than 500 characters are rejected."""
        long_goal = "x" * 501
        with pytest.raises(ValidationError):
            LearningGoal(goal=long_goal)

    @pytest.mark.unit
    def test_context_too_long(self):
        """Test that context longer than 1000 characters is rejected."""
        long_context = "x" * 1001
        with pytest.raises(ValidationError):
            LearningGoal(goal="Valid goal", context=long_context)


class TestStep:
    """Tests for Step model."""

    @pytest.mark.unit
    def test_valid_step(self):
        """Test creating a valid step."""
        step = Step(
            id="step-1",
            title="Python Fundamentals",
            description="Master core Python syntax and data structures",
            estimated_hours=15,
            category="fundamentals",
            prerequisites=[]
        )
        assert step.id == "step-1"
        assert step.title == "Python Fundamentals"
        assert step.estimated_hours == 15
        assert step.category == "fundamentals"

    @pytest.mark.unit
    def test_step_with_prerequisites(self):
        """Test step with prerequisites."""
        step = Step(
            id="step-2",
            title="Advanced Topics",
            description="Deep dive into advanced concepts",
            estimated_hours=20,
            category="practice",
            prerequisites=["step-1"]
        )
        assert step.prerequisites == ["step-1"]

    @pytest.mark.unit
    def test_invalid_category(self):
        """Test that invalid categories are rejected."""
        with pytest.raises(ValidationError):
            Step(
                id="step-1",
                title="Test Step",
                description="Test description",
                estimated_hours=10,
                category="invalid_category",
                prerequisites=[]
            )

    @pytest.mark.unit
    def test_negative_hours(self):
        """Test that negative hours are rejected."""
        with pytest.raises(ValidationError):
            Step(
                id="step-1",
                title="Test Step",
                description="Test description",
                estimated_hours=-5,
                category="fundamentals",
                prerequisites=[]
            )

    @pytest.mark.unit
    def test_excessive_hours(self):
        """Test that hours over 500 are rejected."""
        with pytest.raises(ValidationError):
            Step(
                id="step-1",
                title="Test Step",
                description="Test description",
                estimated_hours=501,
                category="fundamentals",
                prerequisites=[]
            )


class TestLearningPath:
    """Tests for LearningPath model."""

    @pytest.mark.unit
    def test_valid_learning_path(self):
        """Test creating a valid learning path."""
        steps = [
            Step(
                id=f"step-{i}",
                title=f"Step {i}",
                description="Step description",
                estimated_hours=10,
                category="fundamentals",
                prerequisites=[]
            )
            for i in range(1, 6)
        ]

        path = LearningPath(
            path_id="path-123",
            title="Learning Path: Python Basics",
            steps=steps,
            total_hours=50
        )

        assert path.path_id == "path-123"
        assert len(path.steps) == 5
        assert path.total_hours == 50

    @pytest.mark.unit
    def test_path_too_few_steps(self):
        """Test that paths with fewer than 5 steps are rejected."""
        steps = [
            Step(
                id="step-1",
                title="Step 1",
                description="Description",
                estimated_hours=10,
                category="fundamentals",
                prerequisites=[]
            )
        ]

        with pytest.raises(ValidationError):
            LearningPath(
                path_id="path-123",
                title="Test Path",
                steps=steps,
                total_hours=10
            )

    @pytest.mark.unit
    def test_path_too_many_steps(self):
        """Test that paths with more than 8 steps are rejected."""
        steps = [
            Step(
                id=f"step-{i}",
                title=f"Step {i}",
                description="Description",
                estimated_hours=10,
                category="fundamentals",
                prerequisites=[]
            )
            for i in range(1, 10)  # 9 steps
        ]

        with pytest.raises(ValidationError):
            LearningPath(
                path_id="path-123",
                title="Test Path",
                steps=steps,
                total_hours=90
            )


class TestExpandRequest:
    """Tests for ExpandRequest model."""

    @pytest.mark.unit
    def test_valid_expand_request(self):
        """Test creating a valid expand request."""
        request = ExpandRequest(
            step_title="Python Fundamentals",
            step_description="Master core Python syntax"
        )
        assert request.step_title == "Python Fundamentals"
        assert request.step_description == "Master core Python syntax"

    @pytest.mark.unit
    def test_expand_request_title_too_short(self):
        """Test that titles shorter than 5 characters are rejected."""
        with pytest.raises(ValidationError):
            ExpandRequest(
                step_title="Test",
                step_description="Valid description"
            )


class TestExpandedContent:
    """Tests for ExpandedContent model."""

    @pytest.mark.unit
    def test_valid_expanded_content(self):
        """Test creating valid expanded content."""
        content = ExpandedContent(
            content="## Subtasks\n1. Task one\n2. Task two"
        )
        assert "Subtasks" in content.content
        assert "Task one" in content.content
