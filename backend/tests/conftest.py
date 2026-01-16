"""
Test configuration and fixtures.

Provides reusable fixtures for testing the Learning Path Generator backend.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
import os

from app.main import app


@pytest.fixture
def client():
    """
    Create a test client for the FastAPI app.

    Returns:
        TestClient: FastAPI test client
    """
    return TestClient(app)


@pytest.fixture
def mock_openai_response():
    """
    Mock OpenAI API response for path generation.

    Returns:
        dict: Sample learning path data
    """
    return {
        "title": "Learning Path: Python for Data Analysis",
        "steps": [
            {
                "id": "step-1",
                "title": "Python Fundamentals",
                "description": "Master core Python syntax and data structures",
                "estimated_hours": 15,
                "category": "fundamentals",
                "prerequisites": []
            },
            {
                "id": "step-2",
                "title": "NumPy and Pandas Basics",
                "description": "Learn essential data manipulation libraries",
                "estimated_hours": 20,
                "category": "practice",
                "prerequisites": ["step-1"]
            },
            {
                "id": "step-3",
                "title": "Data Visualization",
                "description": "Create insightful visualizations with matplotlib",
                "estimated_hours": 12,
                "category": "practice",
                "prerequisites": ["step-2"]
            },
            {
                "id": "step-4",
                "title": "Real-world Project",
                "description": "Analyze a real dataset from start to finish",
                "estimated_hours": 25,
                "category": "project",
                "prerequisites": ["step-3"]
            },
            {
                "id": "step-5",
                "title": "Advanced Techniques",
                "description": "Explore statistical analysis and machine learning",
                "estimated_hours": 30,
                "category": "fundamentals",
                "prerequisites": ["step-4"]
            }
        ]
    }


@pytest.fixture
def mock_openai_expansion():
    """
    Mock OpenAI API response for step expansion.

    Returns:
        str: Sample expanded content in markdown
    """
    return """## Subtasks
1. Complete Python basics tutorial covering variables, loops, and functions
2. Practice with 20+ coding exercises on data structures
3. Build 3 small projects using lists, dictionaries, and sets
4. Learn about Python's built-in functions and list comprehensions

## Resources
- **Python.org Official Tutorial** - Comprehensive introduction to Python fundamentals
- **Real Python** - In-depth articles and video courses on Python basics
- **LeetCode Easy Problems** - Practice data structure manipulation

## Common Pitfall
Many learners skip understanding list comprehensions and generator expressions, which are crucial for writing Pythonic code. Don't just memorize syntax—understand when and why to use each data structure.

## Success Criteria
- Can write functions with proper error handling
- Comfortable manipulating lists, dicts, and sets without looking up syntax
- Can solve 10 LeetCode easy problems independently
- Understand time/space complexity of basic operations"""


@pytest.fixture
def mock_openai_client(mock_openai_response, mock_openai_expansion):
    """
    Mock OpenAI client for testing without actual API calls.

    Yields:
        MagicMock: Mocked OpenAI client
    """
    with patch('app.routers.paths.client') as mock_client:
        # Create mock response object
        mock_completion = MagicMock()
        mock_completion.choices = [MagicMock()]

        # Set up the mock to return different responses based on context
        def side_effect(*args, **kwargs):
            messages = kwargs.get('messages', [])
            # Check if this is an expansion request by looking for "subtask" in the prompt
            is_expansion = any('subtask' in str(m).lower() or 'detailed breakdown' in str(m).lower() for m in messages)
            if is_expansion:
                mock_completion.choices[0].message.content = mock_openai_expansion
            else:
                import json
                mock_completion.choices[0].message.content = json.dumps(mock_openai_response)
            return mock_completion

        mock_client.chat.completions.create.side_effect = side_effect
        yield mock_client


@pytest.fixture
def sample_goal():
    """
    Sample learning goal for testing.

    Returns:
        dict: Learning goal data
    """
    return {
        "goal": "Learn Python for data analysis",
        "context": "I have basic programming knowledge"
    }


@pytest.fixture
def sample_expand_request():
    """
    Sample expand request for testing.

    Returns:
        dict: Expand request data
    """
    return {
        "step_title": "Python Fundamentals",
        "step_description": "Master core Python syntax and data structures"
    }


@pytest.fixture(autouse=True)
def set_test_env():
    """
    Set test environment variables.

    Automatically used for all tests.
    """
    os.environ['OPENAI_API_KEY'] = 'test-key-12345'
    yield
    # Cleanup after test
    if 'OPENAI_API_KEY' in os.environ:
        del os.environ['OPENAI_API_KEY']
