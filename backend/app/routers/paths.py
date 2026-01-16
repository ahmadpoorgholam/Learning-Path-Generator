"""
API routes for learning path generation and expansion.

This module handles:
- POST /api/generate-path: Generate a complete learning path from a goal
- POST /api/expand-step: Expand a specific step with detailed guidance
"""

from fastapi import APIRouter, HTTPException
from openai import OpenAI
import json
import os
from uuid import uuid4
import logging
from dotenv import load_dotenv

from app.models import LearningGoal, LearningPath, ExpandRequest, ExpandedContent
from app.prompts import SYSTEM_PROMPT, PATH_GENERATION_PROMPT, EXPANSION_PROMPT

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize router
router = APIRouter()

# Initialize OpenAI client (with fallback for testing)
api_key = os.getenv("OPENAI_API_KEY")
if api_key:
    client = OpenAI(api_key=api_key)
    logger.info("OpenAI client initialized successfully")
else:
    # For testing or when API key is not set
    client = None
    logger.warning("OpenAI API key not found - client not initialized")


@router.post("/generate-path", response_model=LearningPath)
async def generate_path(goal: LearningGoal):
    """
    Generate a structured learning path from a user's goal.

    Args:
        goal: LearningGoal object containing the learning objective and optional context

    Returns:
        LearningPath: Structured path with 5-8 sequential steps

    Raises:
        HTTPException: If AI returns invalid JSON or API call fails
    """
    try:
        # Check if OpenAI client is initialized
        if client is None:
            logger.error("OpenAI API key not configured")
            raise HTTPException(
                status_code=500,
                detail="OpenAI API key not configured. Please set OPENAI_API_KEY environment variable."
            )

        logger.info(f"Generating path for goal: {goal.goal[:50]}...")

        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o",  # Using GPT-4o for better JSON formatting
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": PATH_GENERATION_PROMPT.format(
                    goal=goal.goal,
                    context=goal.context or "No additional context provided"
                )}
            ],
            temperature=0.7,
            max_tokens=2000,
            response_format={"type": "json_object"}  # Enforce JSON response
        )

        # Extract and parse response
        content = response.choices[0].message.content.strip()
        logger.info(f"Received response from OpenAI: {content[:100]}...")

        # Parse JSON
        path_data = json.loads(content)

        # Add metadata
        path_data["path_id"] = str(uuid4())
        path_data["total_hours"] = sum(step["estimated_hours"] for step in path_data["steps"])

        # Validate with Pydantic model
        learning_path = LearningPath(**path_data)

        logger.info(f"Successfully generated path with {len(learning_path.steps)} steps")
        return learning_path

    except json.JSONDecodeError as e:
        logger.error(f"JSON decode error: {str(e)}")
        logger.error(f"Raw content: {content if 'content' in locals() else 'N/A'}")
        raise HTTPException(
            status_code=500,
            detail=f"AI returned invalid JSON. Please try again. Error: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Error generating path: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate learning path: {str(e)}"
        )


@router.post("/expand-step", response_model=ExpandedContent)
async def expand_step(request: ExpandRequest):
    """
    Expand a specific learning step with detailed guidance.

    Args:
        request: ExpandRequest containing step title and description

    Returns:
        ExpandedContent: Markdown-formatted detailed breakdown

    Raises:
        HTTPException: If API call fails
    """
    try:
        # Check if OpenAI client is initialized
        if client is None:
            logger.error("OpenAI API key not configured")
            raise HTTPException(
                status_code=500,
                detail="OpenAI API key not configured. Please set OPENAI_API_KEY environment variable."
            )

        logger.info(f"Expanding step: {request.step_title[:50]}...")

        # Call OpenAI API
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": EXPANSION_PROMPT.format(
                    title=request.step_title,
                    description=request.step_description
                )}
            ],
            temperature=0.7,
            max_tokens=1500
        )

        # Extract content
        content = response.choices[0].message.content.strip()
        logger.info(f"Successfully expanded step")

        return ExpandedContent(content=content)

    except Exception as e:
        logger.error(f"Error expanding step: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to expand step: {str(e)}"
        )


@router.get("/health")
async def health_check():
    """Simple health check endpoint."""
    return {
        "status": "healthy",
        "service": "learning-path-generator",
        "openai_key_configured": bool(os.getenv("OPENAI_API_KEY"))
    }
