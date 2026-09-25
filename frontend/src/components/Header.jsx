import React from 'react';
import { ShieldCheck } from 'lucide-react';

export default function Header() {
  return (
    <header className="bg-white border-b border-gray-200">
      <div className="max-w-5xl mx-auto px-4 py-4 flex flex-col sm:flex-row items-center justify-between">
        <div className="flex items-center gap-2">
          <ShieldCheck className="w-8 h-8 text-blue-700" />
          <div>
            <h1 className="text-xl font-bold text-gray-900 leading-tight">Kovai CivicGuide</h1>
            <p className="text-sm text-gray-500 font-medium">Municipal Bylaw & Permit Navigator</p>
          </div>
        </div>
        <div className="mt-4 sm:mt-0">
          <span className="inline-flex items-center rounded-full bg-blue-50 px-3 py-1 text-xs font-medium text-blue-700 ring-1 ring-inset ring-blue-700/10">
            Official-source powered
          </span>
        </div>
      </div>
    </header>
  );
}
