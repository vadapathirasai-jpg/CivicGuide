import React from 'react';

export default function QueryBox({ query, setQuery, onSubmit, loading }) {
  const handleKeyDown = (e) => {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      onSubmit();
    }
  };

  return (
    <div className="max-w-3xl mx-auto px-4 mt-6">
      <div className="bg-white shadow-sm ring-1 ring-gray-900/5 rounded-xl overflow-hidden focus-within:ring-2 focus-within:ring-blue-600">
        <label htmlFor="query" className="sr-only">Your civic question</label>
        <textarea
          id="query"
          rows={3}
          className="block w-full border-0 py-4 px-4 text-gray-900 placeholder:text-gray-400 focus:ring-0 sm:text-lg resize-none"
          placeholder="Ask about building approval, permits, planning rules..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={handleKeyDown}
          disabled={loading}
        />
        <div className="bg-gray-50 px-4 py-3 flex justify-between items-center border-t border-gray-100">
          <span className="text-xs text-gray-500">Press <kbd className="font-mono bg-gray-200 px-1 rounded">Cmd/Ctrl + Enter</kbd> to submit</span>
          <button
            onClick={onSubmit}
            disabled={loading || !query.trim()}
            className="inline-flex items-center rounded-md bg-blue-600 px-4 py-2 text-sm font-semibold text-white shadow-sm hover:bg-blue-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-600 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            Ask CivicGuide
          </button>
        </div>
      </div>
    </div>
  );
}
