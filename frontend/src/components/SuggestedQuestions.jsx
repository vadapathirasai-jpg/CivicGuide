import React from 'react';

const QUESTIONS = [
  "What documents are required for building approval?",
  "What are the parking requirements for a residential building?",
  "Who can prepare or approve building plans?",
  "What forms are required for building approval?"
];

export default function SuggestedQuestions({ onSelect }) {
  return (
    <div className="mt-8 max-w-3xl mx-auto px-4">
      <h3 className="text-sm font-medium text-gray-500 mb-3 text-center sm:text-left">Suggested Questions</h3>
      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
        {QUESTIONS.map((q, idx) => (
          <button
            key={idx}
            onClick={() => onSelect(q)}
            className="text-left px-4 py-3 text-sm text-gray-700 bg-white border border-gray-200 rounded-lg hover:border-blue-500 hover:ring-1 hover:ring-blue-500 transition-all shadow-sm"
          >
            {q}
          </button>
        ))}
      </div>
    </div>
  );
}
