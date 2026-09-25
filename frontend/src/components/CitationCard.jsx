import React from 'react';

export default function CitationCard({ citation }) {
  const {
    label,
    document_title,
    rule,
    section,
    page_start,
    page_end,
    source_url
  } = citation;

  const getPageStr = () => {
    if (page_start && page_end && page_start !== page_end) return `Pages ${page_start}-${page_end}`;
    if (page_start) return `Page ${page_start}`;
    return null;
  };

  const getStructuralStr = () => {
    if (rule) return `Rule: ${rule.replace('Rule ', '')}`;
    if (section) return `Section: ${section.replace('Section ', '')}`;
    return null;
  };

  return (
    <div className="bg-white border border-gray-200 rounded-lg p-5 shadow-sm hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between">
        <div>
          <span className="inline-flex items-center rounded-md bg-gray-50 px-2 py-1 text-xs font-medium text-gray-600 ring-1 ring-inset ring-gray-500/10 mb-2">
            {label.split(' ')[0]} {/* The [C1] part */}
          </span>
          <h4 className="text-sm font-semibold text-gray-900">{document_title || "Official Document"}</h4>
          <div className="mt-1 flex flex-wrap items-center gap-2 text-xs text-gray-500">
            {getStructuralStr() && (
              <span className="bg-gray-100 px-2 py-0.5 rounded">{getStructuralStr()}</span>
            )}
            {getPageStr() && (
              <span className="bg-gray-100 px-2 py-0.5 rounded">{getPageStr()}</span>
            )}
          </div>
        </div>
        {source_url && (
          <a
            href={source_url}
            target="_blank"
            rel="noopener noreferrer"
            className="ml-4 flex-shrink-0 text-sm font-medium text-blue-600 hover:text-blue-500 inline-flex items-center gap-1"
          >
            View Source
            <span aria-hidden="true">&rarr;</span>
          </a>
        )}
      </div>
    </div>
  );
}
