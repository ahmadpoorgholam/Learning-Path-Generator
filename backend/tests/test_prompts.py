"""
Tests for prompt templates.

Tests that prompts are properly formatted and contain required elements.
"""

import pytest
from app.prompts import SYSTEM_PROMPT, PATH_GENERATION_PROMPT, EXPANSION_PROMPT


class TestSystemPrompt:
    """Tests for system prompt."""

    @pytest.mark.unit
    def test_system_prompt_exists(self):
        """Test that system prompt is defined."""
        assert SYSTEM_PROMPT is not None
        assert len(SYSTEM_PROMPT) > 0

    @pytest.mark.unit
    def test_system_prompt_contains_role(self):
        """Test that system prompt defines the AI's role."""
        assert "expert" in SYSTEM_PROMPT.lower()
        assert "learning" in SYSTEM_PROMPT.lower()

    @pytest.mark.unit
    def test_system_prompt_is_string(self):
        """Test that system prompt is a string."""
        assert isinstance(SYSTEM_PROMPT, str)


class TestPathGenerationPrompt:
    """Tests for path generation prompt template."""

    @pytest.mark.unit
    def test_path_prompt_has_placeholders(self):
        """Test that path prompt has required placeholders."""
        assert "{goal}" in PATH_GENERATION_PROMPT
        assert "{context}" in PATH_GENERATION_PROMPT

    @pytest.mark.unit
    def test_path_prompt_formatting(self):
        """Test that path prompt can be formatted correctly."""
        formatted = PATH_GENERATION_PROMPT.format(
            goal="Learn Python",
            context="No prior experience"
        )
        assert "Learn Python" in formatted
        assert "No prior experience" in formatted
        assert "{goal}" not in formatted
        assert "{context}" not in formatted

    @pytest.mark.unit
    def test_path_prompt_contains_instructions(self):
        """Test that path prompt contains clear instructions."""
        prompt = PATH_GENERATION_PROMPT.lower()
        assert "step" in prompt
        assert "json" in prompt

    @pytest.mark.unit
    def test_path_prompt_specifies_count(self):
        """Test that prompt specifies number of steps."""
        assert "5-8" in PATH_GENERATION_PROMPT or "5" in PATH_GENERATION_PROMPT

    @pytest.mark.unit
    def test_path_prompt_specifies_categories(self):
        """Test that prompt mentions step categories."""
        prompt = PATH_GENERATION_PROMPT.lower()
        assert "fundamentals" in prompt or "practice" in prompt or "project" in prompt


class TestExpansionPrompt:
    """Tests for step expansion prompt template."""

    @pytest.mark.unit
    def test_expansion_prompt_has_placeholders(self):
        """Test that expansion prompt has required placeholders."""
        assert "{title}" in EXPANSION_PROMPT
        assert "{description}" in EXPANSION_PROMPT

    @pytest.mark.unit
    def test_expansion_prompt_formatting(self):
        """Test that expansion prompt can be formatted correctly."""
        formatted = EXPANSION_PROMPT.format(
            title="Python Basics",
            description="Learn fundamental concepts"
        )
        assert "Python Basics" in formatted
        assert "Learn fundamental concepts" in formatted
        assert "{title}" not in formatted
        assert "{description}" not in formatted

    @pytest.mark.unit
    def test_expansion_prompt_sections(self):
        """Test that expansion prompt requests specific sections."""
        prompt = EXPANSION_PROMPT.lower()
        assert "subtask" in prompt
        assert "resource" in prompt
        assert "pitfall" in prompt or "mistake" in prompt
        assert "success" in prompt or "criteria" in prompt

    @pytest.mark.unit
    def test_expansion_prompt_markdown_format(self):
        """Test that expansion prompt specifies markdown format."""
        assert "markdown" in EXPANSION_PROMPT.lower()


class TestPromptConsistency:
    """Tests for consistency across prompts."""

    @pytest.mark.unit
    def test_all_prompts_are_strings(self):
        """Test that all prompts are string types."""
        assert isinstance(SYSTEM_PROMPT, str)
        assert isinstance(PATH_GENERATION_PROMPT, str)
        assert isinstance(EXPANSION_PROMPT, str)

    @pytest.mark.unit
    def test_all_prompts_non_empty(self):
        """Test that all prompts have content."""
        assert len(SYSTEM_PROMPT) > 50
        assert len(PATH_GENERATION_PROMPT) > 100
        assert len(EXPANSION_PROMPT) > 100

    @pytest.mark.unit
    def test_no_obvious_typos_in_placeholders(self):
        """Test that placeholders use consistent formatting."""
        # Check PATH_GENERATION_PROMPT
        assert PATH_GENERATION_PROMPT.count("{goal}") >= 1
        assert PATH_GENERATION_PROMPT.count("{context}") >= 1

        # Check EXPANSION_PROMPT
        assert EXPANSION_PROMPT.count("{title}") >= 1
        assert EXPANSION_PROMPT.count("{description}") >= 1
