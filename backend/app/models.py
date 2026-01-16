"""
Pydantic models for type safety and validation.

These models define the structure of requests and responses
for the Learning Path Generator API.
"""

from pydantic import BaseModel, Field
from typing import List, Optional


class LearningGoal(BaseModel):
    """User's learning goal input."""
    goal: str = Field(..., min_length=5, max_length=500, description="The learning objective")
    context: Optional[str] = Field(None, max_length=1000, description="Additional context about background or goals")


class Step(BaseModel):
    """Individual step in a learning path."""
    id: str = Field(..., description="Unique identifier for the step (e.g., 'step-1')")
    title: str = Field(..., min_length=5, max_length=200, description="Brief, action-oriented title")
    description: str = Field(..., min_length=10, max_length=1000, description="What learner will achieve")
    estimated_hours: int = Field(..., ge=1, le=500, description="Realistic time estimate in hours")
    category: str = Field(..., pattern="^(fundamentals|practice|project)$", description="Step category")
    prerequisites: List[str] = Field(default_factory=list, description="IDs of prerequisite steps")


class LearningPath(BaseModel):
    """Complete learning path with multiple steps."""
    path_id: str = Field(..., description="Unique identifier for the path")
    title: str = Field(..., min_length=5, max_length=200, description="Path title")
    steps: List[Step] = Field(..., min_length=5, max_length=8, description="Ordered list of learning steps")
    total_hours: int = Field(..., ge=1, description="Sum of all step hours")


class ExpandRequest(BaseModel):
    """Request to expand a specific step with details."""
    step_title: str = Field(..., min_length=5, max_length=200, description="Title of the step to expand")
    step_description: str = Field(..., min_length=10, max_length=1000, description="Description of the step")


class ExpandedContent(BaseModel):
    """Detailed breakdown of a step."""
    content: str = Field(..., description="Markdown-formatted detailed content")
