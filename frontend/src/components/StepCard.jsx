/**
 * StepCard Component
 *
 * Individual learning step card with:
 * - Checkbox for completion tracking
 * - Step information (title, description, hours, category)
 * - Expandable detailed breakdown
 */

import { useState } from 'react';
import { expandStep } from '../services/api';
import ExpandedDetail from './ExpandedDetail';

// Category configuration for icons and colors
const CATEGORY_CONFIG = {
  fundamentals: { icon: '📚', label: 'Learn', color: 'blue' },
  practice: { icon: '🛠️', label: 'Practice', color: 'orange' },
  project: { icon: '🚀', label: 'Build', color: 'green' }
};

export default function StepCard({
  step,
  index,
  isCompleted,
  expandedContent,
  onToggle,
  onExpanded
}) {
  const [isExpanded, setIsExpanded] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const config = CATEGORY_CONFIG[step.category] || CATEGORY_CONFIG.fundamentals;

  const handleExpand = async () => {
    // If already expanded, just toggle visibility
    if (expandedContent) {
      setIsExpanded(!isExpanded);
      return;
    }

    // Otherwise, fetch the content
    if (!isExpanded) {
      setLoading(true);
      setError(null);
      try {
        const result = await expandStep(step.title, step.description);
        onExpanded(result.content);
        setIsExpanded(true);
      } catch (err) {
        setError('Failed to load details. Please try again.');
        console.error('Expansion failed:', err);
      } finally {
        setLoading(false);
      }
    } else {
      setIsExpanded(false);
    }
  };

  return (
    <div className={`step-card ${isCompleted ? 'completed' : ''}`}>
      <div className="step-card-main">
        {/* Checkbox */}
        <input
          type="checkbox"
          checked={isCompleted}
          onChange={onToggle}
          className="step-checkbox"
          aria-label={`Mark ${step.title} as ${isCompleted ? 'incomplete' : 'complete'}`}
        />

        {/* Content */}
        <div className="step-content">
          <div className="step-header">
            <span className="step-number">{index + 1}.</span>
            <h3 className="step-title">{step.title}</h3>
            <span className={`step-badge badge-${config.color}`}>
              <span className="badge-icon">{config.icon}</span>
              {config.label}
            </span>
          </div>

          <p className="step-description">{step.description}</p>

          <div className="step-meta">
            <span className="step-hours">⏱️ {step.estimated_hours}h</span>
            {step.prerequisites && step.prerequisites.length > 0 && (
              <span className="step-prereq">
                📋 Requires: {step.prerequisites.join(', ')}
              </span>
            )}
          </div>

          {/* Expand Button */}
          <button
            onClick={handleExpand}
            disabled={loading}
            className="expand-button"
          >
            {loading ? (
              <>
                <span className="spinner"></span>
                Loading details...
              </>
            ) : (
              <>
                <span className="expand-icon">{isExpanded ? '▲' : '▼'}</span>
                {isExpanded ? 'Hide details' : 'Show detailed breakdown'}
              </>
            )}
          </button>

          {/* Error Message */}
          {error && (
            <div className="error-message">
              {error}
            </div>
          )}

          {/* Expanded Content */}
          {isExpanded && expandedContent && (
            <ExpandedDetail content={expandedContent} />
          )}
        </div>
      </div>
    </div>
  );
}
