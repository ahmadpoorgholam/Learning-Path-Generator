/**
 * PathView Component
 *
 * Displays the complete learning path with all steps.
 * Container for multiple StepCard components.
 */

import StepCard from './StepCard';

export default function PathView({
  path,
  completedSteps,
  expandedSteps,
  onStepToggle,
  onStepExpanded
}) {
  return (
    <div className="path-view">
      <div className="path-header">
        <h2 className="path-title">{path.title}</h2>
        <p className="path-info">
          Estimated time: <strong>{path.total_hours} hours</strong>
        </p>
      </div>

      <div className="steps-container">
        {path.steps.map((step, index) => (
          <StepCard
            key={step.id}
            step={step}
            index={index}
            isCompleted={completedSteps.has(step.id)}
            expandedContent={expandedSteps[step.id]}
            onToggle={() => onStepToggle(step.id)}
            onExpanded={(content) => onStepExpanded(step.id, content)}
          />
        ))}
      </div>
    </div>
  );
}
