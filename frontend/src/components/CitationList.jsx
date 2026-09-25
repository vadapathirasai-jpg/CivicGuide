import React from 'react';
import CitationCard from './CitationCard';

export default function CitationList({ citations, retrievedCount }) {
  if (!citations || citations.length === 0) {
    return (
      <div className="max-w-3xl mx-auto px-4 mt-6 mb-12">
        <p className="text-sm text-gray-500 italic text-center">
          No official source passages were retrieved for this question.
        </p>
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto px-4 mt-8 mb-16">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold text-gray-900">Official Sources</h3>
        {retrievedCount > 0 && (
          <span className="text-xs text-gray-500 font-medium bg-gray-100 px-2 py-1 rounded">
            {retrievedCount} official source passages retrieved
          </span>
        )}
      </div>
      <div className="grid grid-cols-1 gap-4">
        {citations.map((cit, idx) => (
          <CitationCard key={cit.citation_id || idx} citation={cit} />
        ))}
      </div>
    </div>
  );
}
