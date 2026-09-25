import os
import json
import pymupdf

def load_metadata(json_path):
    if not os.path.exists(json_path):
        return []
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_pdf(pdf_path, metadata):
    doc = pymupdf.open(pdf_path)
    
    extracted_data = {
        "document": {
            "document_id": metadata.get("title", "").replace(" ", "_"),
            "document_title": metadata.get("title"),
            "source_url": metadata.get("source_url"),
            "source_organization": metadata.get("organization"),
            "category": metadata.get("category"),
            "document_type": metadata.get("document_type"),
            "local_path": metadata.get("local_path") or pdf_path,
            "scope": metadata.get("scope"),
            "retrieval_date": metadata.get("retrieved_date"),
            "verification_status": metadata.get("status")
        },
        "pages": []
    }
    
    report_data = {
        "document_name": os.path.basename(pdf_path),
        "page_count": doc.page_count,
        "pages_processed": 0,
        "pages_with_text": 0,
        "pages_with_low_text": 0,
        "pages_with_no_text": 0,
        "tables_detected": 0,
        "extraction_errors": [],
        "total_extracted_characters": 0
    }
    
    for page_index in range(doc.page_count):
        page = doc[page_index]
        page_number = page_index + 1
        
        try:
            # Extract text preserving reading order (using blocks, but get_text("text") is standard for reading order)
            # PyMuPDF's "text" extraction is generally very good at layout preservation
            text = page.get_text("text")
            char_count = len(text.strip())
            
            # Extract tables
            tables = []
            try:
                found_tables = page.find_tables()
                if found_tables:
                    for i, table in enumerate(found_tables):
                        extracted_table = table.extract()
                        if extracted_table:
                            tables.append({
                                "table_id": f"page_{page_number}_table_{i+1}",
                                "page_number": page_number,
                                "content": extracted_table
                            })
                            report_data["tables_detected"] += 1
            except Exception as e:
                report_data["extraction_errors"].append(f"Table extraction error on page {page_number}: {str(e)}")
            
            if char_count == 0:
                status = "no_text"
                report_data["pages_with_no_text"] += 1
            elif char_count < 100:
                status = "low_text"
                report_data["pages_with_low_text"] += 1
            else:
                status = "text"
                report_data["pages_with_text"] += 1
                
            extracted_data["pages"].append({
                "page_number": page_number,
                "extracted_text": text,
                "extraction_status": status,
                "tables": tables
            })
            
            report_data["pages_processed"] += 1
            report_data["total_extracted_characters"] += char_count
            
        except Exception as e:
            report_data["extraction_errors"].append(f"Text extraction error on page {page_number}: {str(e)}")
            extracted_data["pages"].append({
                "page_number": page_number,
                "extracted_text": "",
                "extraction_status": "error",
                "tables": []
            })
            report_data["pages_processed"] += 1
            
    doc.close()
    return extracted_data, report_data

def process_all_documents():
    base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    metadata_path = os.path.join(base_dir, 'data', 'metadata', 'sources.json')
    processed_dir = os.path.join(base_dir, 'data', 'processed')
    
    os.makedirs(processed_dir, exist_ok=True)
    
    metadata_list = load_metadata(metadata_path)
    
    full_report = {"documents": []}
    
    # We only want to process the 4 PDFs that we downloaded
    pdf_files_to_process = [
        "backend/data/raw/01_TAMIL_NADU/TNCDBR/TNCDBR_2019.pdf",
        "backend/data/raw/01_TAMIL_NADU/LAWS/Tamil_Nadu_Town_and_Country_Planning_Act_1971.pdf",
        "backend/data/raw/01_TAMIL_NADU/LAWS/Tamil_Nadu_Urban_Local_Bodies_Act_1998.pdf",
        "backend/data/raw/01_TAMIL_NADU/LAWS/Tamil_Nadu_Urban_Local_Bodies_Rules_2023.pdf"
    ]
    
    workspace_dir = os.path.dirname(base_dir) # Kovai-CivicGuide
    
    for pdf_path in pdf_files_to_process:
        abs_path = os.path.join(workspace_dir, pdf_path)
        
        if not os.path.exists(abs_path):
            print(f"File not found: {abs_path}")
            continue
            
        # Find corresponding metadata
        doc_metadata = {}
        for m in metadata_list:
            if m.get("local_path") == pdf_path:
                doc_metadata = m
                break
        
        print(f"Processing {abs_path}...")
        extracted_data, report_data = extract_pdf(abs_path, doc_metadata)
        
        filename = os.path.basename(abs_path).replace('.pdf', '.json')
        output_path = os.path.join(processed_dir, filename)
        
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(extracted_data, f, ensure_ascii=False, indent=2)
            
        full_report["documents"].append(report_data)
        
    report_path = os.path.join(base_dir, 'data', 'metadata', 'extraction_report.json')
    with open(report_path, 'w', encoding='utf-8') as f:
        json.dump(full_report, f, ensure_ascii=False, indent=2)
        
    print(f"Extraction complete. Report saved to {report_path}")

if __name__ == "__main__":
    process_all_documents()
