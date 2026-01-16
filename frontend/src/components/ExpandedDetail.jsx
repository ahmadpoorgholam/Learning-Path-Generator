/**
 * ExpandedDetail Component
 *
 * Renders detailed step breakdown with markdown support.
 * Shows subtasks, resources, pitfalls, and success criteria.
 */

import ReactMarkdown from 'react-markdown';

export default function ExpandedDetail({ content }) {
  return (
    <div className="expanded-detail">
      <ReactMarkdown
        components={{
          h2: ({ children }) => <h2 className="detail-heading">{children}</h2>,
          h3: ({ children }) => <h3 className="detail-subheading">{children}</h3>,
          ul: ({ children }) => <ul className="detail-list">{children}</ul>,
          ol: ({ children }) => <ol className="detail-ordered-list">{children}</ol>,
          li: ({ children }) => <li className="detail-list-item">{children}</li>,
          p: ({ children }) => <p className="detail-paragraph">{children}</p>,
          strong: ({ children }) => <strong className="detail-bold">{children}</strong>,
        }}
      >
        {content}
      </ReactMarkdown>
    </div>
  );
}
