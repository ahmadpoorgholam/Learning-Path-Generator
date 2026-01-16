"""
Centralized prompt management for OpenAI API calls.

This module contains all system prompts and templates used for
generating learning paths and expanding step details.
"""

# System prompt that sets the AI's role and behavior
SYSTEM_PROMPT = """You are an expert learning path architect with deep knowledge across all domains.
Your role is to create structured, actionable learning paths that prevent overwhelm and guide learners
step-by-step from beginner to competent practitioner.

Key principles:
- Break complex goals into digestible milestones
- Sequence learning from foundations to advanced
- Provide realistic time estimates
- Focus on actionable outcomes"""


# Template for generating a complete learning path
PATH_GENERATION_PROMPT = """Create a comprehensive learning path for the following goal:

**Goal:** {goal}

**Additional Context:** {context}

**Requirements:**
1. Generate exactly 5-8 sequential steps (no more, no less)
2. Order steps logically: Foundations → Practice → Projects → Advanced
3. Each step must be a clear, actionable milestone
4. Provide realistic time estimates in hours (be conservative but not excessive)
5. Categorize each step as EXACTLY one of: "fundamentals", "practice", or "project"
6. Only add prerequisites if a step truly requires another step to be completed first

**Output Format:**
You MUST return ONLY valid JSON with NO markdown formatting, NO code blocks, and NO explanations.
Use this EXACT structure:

{{
  "title": "Learning Path: [Brief Goal Description]",
  "steps": [
    {{
      "id": "step-1",
      "title": "Brief, action-oriented title (max 10 words)",
      "description": "Clear explanation of what learner will achieve and why it matters (2-3 sentences)",
      "estimated_hours": 15,
      "category": "fundamentals",
      "prerequisites": []
    }},
    {{
      "id": "step-2",
      "title": "Next step title",
      "description": "Description of this step",
      "estimated_hours": 20,
      "category": "practice",
      "prerequisites": ["step-1"]
    }}
  ]
}}

**Important:**
- Return ONLY the JSON object
- Do NOT wrap it in markdown code blocks
- Do NOT add any explanatory text before or after
- Ensure all JSON is properly formatted and valid"""


# Template for expanding a specific step with detailed guidance
EXPANSION_PROMPT = """Provide a detailed breakdown for the following learning step:

**Step Title:** {title}

**Step Description:** {description}

**Your Task:**
Create a comprehensive guide that helps a learner successfully complete this step. Include:

1. **Subtasks** (3-5 items)
   - Specific, actionable items with concrete deliverables
   - Each subtask should be completable and verifiable
   - Order them logically from first to last

2. **Resources** (2-4 items)
   - High-quality learning resources (courses, documentation, tutorials, books)
   - Prefer free/accessible resources when possible
   - Include brief descriptions of what each resource offers

3. **Common Pitfall**
   - ONE critical mistake that learners frequently make at this stage
   - Explain why it happens and how to avoid it

4. **Success Criteria**
   - Clear indicators that demonstrate mastery of this step
   - Concrete examples of what "done" looks like
   - How learner can self-assess their understanding

**Format your response in clean markdown with these exact section headers:**

## Subtasks
[numbered list]

## Resources
[bulleted list with descriptions]

## Common Pitfall
[paragraph]

## Success Criteria
[bulleted list or paragraph]

Keep the tone practical, encouraging, and specific. Avoid vague advice."""
