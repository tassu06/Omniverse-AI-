
import os
import sys
import argparse


from src.ingest import DocumentIngestionFactory 
from src.extractor import execute_gemini_extraction
from src.auditor import audit_extraction_constraints
from src.formatter import export_to_json, export_to_xml, export_to_csv

def run_omniparse_pipeline(input_file_path: str, export_format: str):
    """
    Executes the core universal parsing pipeline from end to end.
    Ingests the file, extracts the schema, and exports only the chosen format.
    """
    target_format = export_format.lower()
    
    # [1/4] INGESTION FACTORY
    # Normalize the incoming file format into clean data payloads
    data_mode, normalized_payload = DocumentIngestionFactory.process_input(input_file_path)
    
    # [2/4] GEMINI CORE EXTRACTION
    # Execute the structured content generation pipeline via the Google API
    parsed_output = execute_gemini_extraction(data_mode, normalized_payload)
    
    # [3/4] CONSTRAINTS AUDIT
    # Evaluate data against core business rules to check for layout issues
    passed, error_logs = audit_extraction_constraints(parsed_output)
    if not passed:
        return False, f"Validation Failed: {error_logs}", None
        
    # [4/4] POLYMORPHIC EXPORT ROUTING
    out_path = ""
    if target_format == "json":
        out_path = os.path.join("outputs", "extracted_data.json")
        export_to_json(parsed_output, out_path)
    elif target_format == "xml":
        out_path = os.path.join("outputs", "extracted_data.xml")
        export_to_xml(parsed_output, out_path)
    elif target_format == "csv":
        out_path = os.path.join("outputs", "extracted_data.csv")
        export_to_csv(parsed_output, out_path)
        
    return True, "Success!", out_path


if __name__ == "__main__":
    # If the user types extra flags in the terminal, use the Argparse mechanism
    if len(sys.argv) > 1:
        parser = argparse.ArgumentParser(description="OmniParse AI Terminal Hook")
        parser.add_argument("--file", type=str, required=True, help="Input file path")
        parser.add_argument("--format", type=str, default="json", choices=["json", "xml", "csv"])
        args = parser.parse_args()
        
        success, msg, path = run_omniparse_pipeline(args.file, args.format)
        print(f"[{'SUCCESS' if success else 'FAILED'}] {msg} -> {path}")
    
    # If they just double-clicked or ran it cleanly, launch the Streamlit app automatically
    else:
        print("\n[DUAL-MODE] No terminal arguments detected. Launching Streamlit interface...")
        os.system("streamlit run app.py")