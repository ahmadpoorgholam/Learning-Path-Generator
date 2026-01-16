/**
 * API service for communicating with the Learning Path Generator backend.
 *
 * Base URL: Configurable via VITE_API_URL environment variable
 * Default: http://localhost:8000/api
 *
 * Available endpoints:
 * - POST /generate-path: Generate a learning path from a goal
 * - POST /expand-step: Get detailed breakdown of a specific step
 */

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

/**
 * Generate a learning path from a user's goal.
 *
 * @param {string} goal - The learning objective
 * @param {string|null} context - Optional additional context
 * @returns {Promise<Object>} Learning path with steps
 * @throws {Error} If the API call fails
 */
export const generatePath = async (goal, context = null) => {
  try {
    const response = await fetch(`${API_BASE}/generate-path`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({ goal, context })
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Failed to generate path');
    }

    return await response.json();
  } catch (error) {
    console.error('Error generating path:', error);
    throw error;
  }
};

/**
 * Expand a specific step to get detailed guidance.
 *
 * @param {string} stepTitle - The title of the step to expand
 * @param {string} stepDescription - The description of the step
 * @returns {Promise<Object>} Expanded content with subtasks, resources, etc.
 * @throws {Error} If the API call fails
 */
export const expandStep = async (stepTitle, stepDescription) => {
  try {
    const response = await fetch(`${API_BASE}/expand-step`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify({
        step_title: stepTitle,
        step_description: stepDescription
      })
    });

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      throw new Error(errorData.detail || 'Failed to expand step');
    }

    return await response.json();
  } catch (error) {
    console.error('Error expanding step:', error);
    throw error;
  }
};
