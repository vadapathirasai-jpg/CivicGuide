import React from 'react';

export default function AnswerCard({ answer }) {
  if (!answer) return null;
  
  // Basic markdown-like rendering: convert newlines to <br> or <p>
  const paragraphs = answer.split('\n').filter(p => p.trim() !== '');

  return (
    <div className="max-w-3xl mx-auto px-4 mt-8">
      <div className="bg-white rounded-xl shadow-sm ring-1 ring-gray-900/5 p-6 sm:p-8">
        <h2 className="text-lg font-semibold text-gray-900 mb-4 border-b border-gray-100 pb-2">Answer</h2>
        <div className="prose prose-blue max-w-none text-gray-700 space-y-4">
          {paragraphs.map((p, idx) => (
            <p key={idx} className="leading-relaxed">{p}</p>
          ))}
        </div>
      </div>
    </div>
  );
}
