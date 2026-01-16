/**
 * ProgressBar Component
 *
 * Visual indicator of learning path completion.
 * Shows completed/total steps and percentage.
 */

export default function ProgressBar({ percentage, completed, total }) {
  return (
    <div className="progress-bar-container">
      <div className="progress-info">
        <span className="progress-text">
          Progress: {completed} / {total} steps
        </span>
        <span className="progress-percentage">
          {Math.round(percentage)}%
        </span>
      </div>
      <div className="progress-track">
        <div
          className="progress-fill"
          style={{ width: `${percentage}%` }}
        />
      </div>
    </div>
  );
}
