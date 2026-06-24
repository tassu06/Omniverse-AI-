# =======================================================
# QUALITY CONTROL AUDIT SYSTEM (src/auditor.py)
# =======================================================

def audit_extraction_constraints(parsed_data) -> tuple[bool, list[str]]:
    """
    Evaluates the parsed data object against business quality rules.
    Returns a tuple containing: (Passed Status True/False, List of Error Strings)
    """
    error_alerts = []
    
    # Check document classification/type properties safely
    doc_type = getattr(parsed_data, "document_type", None) or getattr(parsed_data, "document_classification", None)
    
    if not doc_type or doc_type == "UNKNOWN":
        error_alerts.append("Document classification evaluated as missing or UNKNOWN.")
        
    # Validation Pass Tracker Check
    validation_success = len(error_alerts) == 0
    return validation_success, error_alerts