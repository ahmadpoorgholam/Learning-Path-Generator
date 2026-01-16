/**
 * Main App Component
 *
 * Root component that manages:
 * - Current learning path state
 * - Completed steps tracking
 * - Expanded steps content
 * - Progress calculation
 */

import { useState } from 'react';
import GoalInput from './components/GoalInput';
import PathView from './components/PathView';
import ProgressBar from './components/ProgressBar';
import './App.css';

function App() {
  const [currentPath, setCurrentPath] = useState(null);
  const [completedSteps, setCompletedSteps] = useState(new Set());
  const [expandedSteps, setExpandedSteps] = useState({});

  const handlePathGenerated = (path) => {
    setCurrentPath(path);
    setCompletedSteps(new Set());
    setExpandedSteps({});
  };

  const handleStepToggle = (stepId) => {
    setCompletedSteps(prev => {
      const newSet = new Set(prev);
      if (newSet.has(stepId)) {
        newSet.delete(stepId);
      } else {
        newSet.add(stepId);
      }
      return newSet;
    });
  };

  const handleStepExpanded = (stepId, content) => {
    setExpandedSteps(prev => ({
      ...prev,
      [stepId]: content
    }));
  };

  const progressPercentage = currentPath
    ? (completedSteps.size / currentPath.steps.length) * 100
    : 0;

  return (
    <div className="app">
      <div className="container">
        <header className="app-header">
          <h1 className="app-title">
            🎯 Learning Path Generator
          </h1>
          <p className="app-subtitle">
            Break down any skill into actionable steps
          </p>
        </header>

        <div className="app-content">
          {/* Input Panel */}
          <div className="input-panel">
            <GoalInput onPathGenerated={handlePathGenerated} />
          </div>

          {/* Path Display */}
          {currentPath && (
            <div className="path-panel">
              <ProgressBar
                percentage={progressPercentage}
                completed={completedSteps.size}
                total={currentPath.steps.length}
              />
              <PathView
                path={currentPath}
                completedSteps={completedSteps}
                expandedSteps={expandedSteps}
                onStepToggle={handleStepToggle}
                onStepExpanded={handleStepExpanded}
              />
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;
