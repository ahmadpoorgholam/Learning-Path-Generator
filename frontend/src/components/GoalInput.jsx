/**
 * GoalInput Component
 *
 * Form for entering learning goals with:
 * - Textarea for goal input
 * - Example goals for quick start
 * - Loading state during generation
 * - Error handling
 */

import { useState } from 'react';
import { generatePath } from '../services/api';

const EXAMPLE_GOALS = [
  "Learn Python for data analysis",
  "Master React hooks and state management",
  "Build REST APIs with FastAPI",
  "Understand machine learning fundamentals",
  "Learn SQL for database management"
];

export default function GoalInput({ onPathGenerated }) {
  const [goal, setGoal] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!goal.trim()) {
      setError('Please enter a learning goal');
      return;
    }

    if (goal.trim().length < 5) {
      setError('Goal must be at least 5 characters');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const path = await generatePath(goal.trim());
      onPathGenerated(path);
    } catch (err) {
      setError(err.message || 'Failed to generate path. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  const handleExampleClick = (example) => {
    setGoal(example);
    setError(null);
  };

  return (
    <div className="goal-input-container">
      <h2 className="input-title">
        <span className="title-icon">✨</span>
        What do you want to learn?
      </h2>

      <form onSubmit={handleSubmit} className="goal-form">
        <textarea
          value={goal}
          onChange={(e) => setGoal(e.target.value)}
          placeholder="E.g., Learn machine learning for predictive analytics"
          className="goal-textarea"
          rows={4}
          disabled={loading}
          maxLength={500}
        />

        <button
          type="submit"
          disabled={loading || !goal.trim()}
          className="generate-button"
        >
          {loading ? (
            <>
              <span className="spinner"></span>
              Generating...
            </>
          ) : (
            'Generate Learning Path'
          )}
        </button>
      </form>

      {error && (
        <div className="error-box">
          {error}
        </div>
      )}

      <div className="examples-section">
        <p className="examples-label">Try an example:</p>
        <div className="examples-list">
          {EXAMPLE_GOALS.map((example, idx) => (
            <button
              key={idx}
              onClick={() => handleExampleClick(example)}
              className="example-button"
              disabled={loading}
            >
              {example}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
