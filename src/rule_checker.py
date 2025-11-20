"""Task 4 - Apply the 6 rule checks"""

import re


def check_rules(text: str, parsed_sections: dict) -> list:
    """
    Apply 6 rule checks based on Universal Credit Act requirements.
    
    Args:
        text: Full document text
        parsed_sections: Parsed document sections
        
    Returns:
        List of dictionaries with check results for each rule
    """
    results = []
    
    # Rule 1: Act must define key terms
    definitions_found = bool(parsed_sections["definitions"] and len(parsed_sections["definitions"]) > 50)
    definitions_terms = re.findall(r'(?:universal credit|claimant|assessment|benefit)', text, re.IGNORECASE)
    
    results.append({
        "rule": "Act must define key terms",
        "status": "pass" if definitions_found else "fail",
        "evidence": "Section on Definitions found with key terms" if definitions_found else "No definitions section found",
        "confidence": min(95, 70 + len(definitions_terms) * 5) if definitions_found else 20
    })
    
    # Rule 2: Act must specify eligibility criteria
    eligibility_found = bool(parsed_sections["eligibility"] and len(parsed_sections["eligibility"]) > 50)
    eligibility_keywords = re.findall(r'(?:eligible|eligibility|entitled|age|resident|income)', text, re.IGNORECASE)
    
    results.append({
        "rule": "Act must specify eligibility criteria",
        "status": "pass" if eligibility_found else "fail",
        "evidence": "Eligibility criteria specified" if eligibility_found else "No eligibility criteria found",
        "confidence": min(95, 60 + len(eligibility_keywords) * 3) if eligibility_found else 15
    })
    
    # Rule 3: Act must specify responsibilities of the administering authority
    responsibilities_found = bool(parsed_sections["responsibilities"] and len(parsed_sections["responsibilities"]) > 50)
    authority_keywords = re.findall(r'(?:secretary of state|authority|minister|department|administer)', text, re.IGNORECASE)
    
    results.append({
        "rule": "Act must specify responsibilities of the administering authority",
        "status": "pass" if responsibilities_found else "fail",
        "evidence": "Administrative responsibilities defined" if responsibilities_found else "No clear administrative responsibilities",
        "confidence": min(95, 65 + len(authority_keywords) * 4) if responsibilities_found else 25
    })
    
    # Rule 4: Act must include enforcement or penalties
    penalties_found = bool(parsed_sections["penalties"] and len(parsed_sections["penalties"]) > 50)
    penalty_keywords = re.findall(r'(?:penalty|penalties|enforcement|sanction|breach|offence|fraud)', text, re.IGNORECASE)
    
    results.append({
        "rule": "Act must include enforcement or penalties",
        "status": "pass" if penalties_found else "fail",
        "evidence": "Enforcement and penalty provisions included" if penalties_found else "No enforcement provisions found",
        "confidence": min(95, 60 + len(penalty_keywords) * 5) if penalties_found else 20
    })
    
    # Rule 5: Act must include payment calculation or entitlement structure
    payments_found = bool(parsed_sections["payments"] and len(parsed_sections["payments"]) > 50)
    payment_keywords = re.findall(r'(?:payment|calculate|calculation|amount|entitlement|standard allowance)', text, re.IGNORECASE)
    
    results.append({
        "rule": "Act must include payment calculation or entitlement structure",
        "status": "pass" if payments_found else "fail",
        "evidence": "Payment calculation structure defined" if payments_found else "No payment structure found",
        "confidence": min(95, 65 + len(payment_keywords) * 4) if payments_found else 18
    })
    
    # Rule 6: Act must include record-keeping or reporting requirements
    records_found = bool(parsed_sections["record_keeping"] and len(parsed_sections["record_keeping"]) > 50)
    record_keywords = re.findall(r'(?:record|records|report|reporting|information|data|maintain)', text, re.IGNORECASE)
    
    results.append({
        "rule": "Act must include record-keeping or reporting requirements",
        "status": "pass" if records_found else "fail",
        "evidence": "Record-keeping requirements specified" if records_found else "No record-keeping requirements found",
        "confidence": min(95, 60 + len(record_keywords) * 3) if records_found else 22
    })
    
    return results
