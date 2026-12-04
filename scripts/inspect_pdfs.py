import os
import json
import re

try:
    import fitz
except ImportError:
    print("PyMuPDF is missing")
    exit(1)

files_to_inspect = [
    "backend/data/raw/01_TAMIL_NADU/TNCDBR/TNCDBR_2019.pdf",
    "backend/data/raw/01_TAMIL_NADU/LAWS/Tamil_Nadu_Town_and_Country_Planning_Act_1971.pdf",
    "backend/data/raw/01_TAMIL_NADU/LAWS/Tamil_Nadu_Urban_Local_Bodies_Act_1998.pdf",
    "backend/data/raw/01_TAMIL_NADU/LAWS/Tamil_Nadu_Urban_Local_Bodies_Rules_2023.pdf"
]

report = {"documents": []}

for file_path in files_to_inspect:
    abs_path = os.path.abspath(file_path)
    if not os.path.exists(abs_path):
        print(f"File not found: {abs_path}")
        continue
        
    doc = fitz.open(abs_path)
    page_count = doc.page_count
    file_size = os.path.getsize(abs_path)
    
    # Text extraction test
    pages_to_test = []
    if page_count > 0:
        pages_to_test.extend(range(min(3, page_count)))
    if page_count > 5:
        mid = page_count // 2
        pages_to_test.extend([mid, mid+1])
    if page_count > 3:
        pages_to_test.extend(range(max(3, page_count-2), page_count))
        
    pages_to_test = sorted(list(set(pages_to_test)))
    
    total_chars = 0
    low_text_pages = []
    scanned_pages = []
    all_text = ""
    
    headers = []
    footers = []
    
    for p_num in pages_to_test:
        page = doc[p_num]
        text = page.get_text("text")
        char_count = len(text.strip())
        total_chars += char_count
        all_text += text + "\n"
        
        if char_count < 100:
            low_text_pages.append(p_num + 1)
            # check if it has images
            if len(page.get_images()) > 0:
                scanned_pages.append(p_num + 1)
                
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        if lines:
            headers.append(lines[0])
            footers.append(lines[-1])
            
    # Check repeating headers/footers
    has_repeating_headers = len(set(headers)) < len(headers) if len(headers) > 2 else False
    has_repeating_footers = len(set(footers)) < len(footers) if len(footers) > 2 else False
    
    # Check page numbers
    has_page_numbers = any(re.match(r'^\d+$', f) for f in footers) or any(re.match(r'^\d+$', h) for h in headers)
    
    # Structure detection
    text_lower = all_text.lower()
    contains_tables = "table" in text_lower or len([b for p in pages_to_test for b in doc[p].get_text("blocks") if b[6] == 1]) > 0
    contains_forms = "form " in text_lower or "form-" in text_lower
    contains_schedules = "schedule" in text_lower
    contains_annexures = "annexure" in text_lower
    
    structure = []
    if re.search(r'\bchapter\b', text_lower): structure.append("Chapters")
    if re.search(r'\bpart\b', text_lower): structure.append("Parts")
    if re.search(r'\bsection\b', text_lower): structure.append("Sections")
    if re.search(r'\brule\b', text_lower): structure.append("Rules")
    if re.search(r'\bschedule\b', text_lower): structure.append("Schedules")
    if re.search(r'\bappendix\b', text_lower): structure.append("Appendices")
    if re.search(r'\bannexure\b', text_lower): structure.append("Annexures")
    if re.search(r'\btable\b', text_lower): structure.append("Tables")
    if re.search(r'\bform\b', text_lower): structure.append("Forms")
    
    # Determine extraction quality
    avg_chars_per_tested_page = total_chars / len(pages_to_test) if pages_to_test else 0
    
    if avg_chars_per_tested_page < 100 and len(scanned_pages) == len(pages_to_test):
        quality = "SCANNED"
        reason = "Most tested pages contain images and very little extractable text."
    elif avg_chars_per_tested_page < 500:
        quality = "POOR"
        reason = "Extractable text exists but is very sparse, potentially heavily garbled."
    elif len(low_text_pages) > 0 and len(low_text_pages) < len(pages_to_test):
        quality = "PARTIAL"
        reason = "Most text is extractable but some pages have problematic formatting or images."
    else:
        quality = "GOOD"
        reason = "Selectable text is extracted correctly with sufficient volume per page."

    report["documents"].append({
        "document_name": os.path.basename(abs_path),
        "local_path": file_path,
        "file_size_bytes": file_size,
        "page_count": page_count,
        "text_extractable": total_chars > 0,
        "scanned_pages": scanned_pages,
        "low_text_pages": low_text_pages,
        "extraction_quality": quality,
        "estimated_text_characters": total_chars,
        "contains_tables": contains_tables,
        "contains_forms": contains_forms,
        "contains_schedules": contains_schedules,
        "contains_annexures": contains_annexures,
        "has_repeating_headers": has_repeating_headers,
        "has_repeating_footers": has_repeating_footers,
        "has_page_numbers": has_page_numbers,
        "structure_detected": structure,
        "notes": reason
    })
    
out_path = "backend/data/metadata/pdf_inspection_report.json"
with open(out_path, "w") as f:
    json.dump(report, f, indent=2)

print(f"Report saved to {out_path}")
print(f"Inspected {len(report['documents'])} PDFs.")
