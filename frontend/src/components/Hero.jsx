import React from 'react';

export default function Hero() {
  return (
    <div className="py-10 text-center px-4">
      <h2 className="text-3xl font-extrabold text-gray-900 sm:text-4xl">
        Understand Coimbatore municipal rules and procedures in simple language.
      </h2>
      <p className="mt-4 text-lg leading-6 text-gray-600 max-w-2xl mx-auto">
        Ask about building approvals, planning rules, permits, documents, procedures and related civic regulations.
      </p>
      <div className="mt-6 flex justify-center">
        <p className="text-sm text-gray-500 font-medium flex items-center gap-2">
          <svg className="w-4 h-4 text-green-600" fill="currentColor" viewBox="0 0 20 20">
            <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
          </svg>
          Answers are grounded in retrieved official government sources.
        </p>
      </div>
    </div>
  );
}
