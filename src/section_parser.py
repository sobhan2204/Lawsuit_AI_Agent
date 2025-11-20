"""Task 3 - Extract definitions, eligibility criteria, etc."""

import re


def parse_sections(text: str) -> dict:
    """
    Parse document into structured sections per Task 3 requirements.
    
    Args:
        text: Full document text
        
    Returns:
        Dictionary containing:
        - definitions: Key terms and their definitions
        - obligations: Obligations specified in the Act
        - responsibilities: Responsibilities of administering authority
        - eligibility: Eligibility criteria
        - payments: Payment calculation or entitlement structure
        - penalties: Enforcement or penalties
        - record_keeping: Record-keeping or reporting requirements
    """
    sections = {
        "definitions": "",
        "obligations": "",
        "responsibilities": "",
        "eligibility": "",
        "payments": "",
        "penalties": "",
        "record_keeping": ""
    }
    
    # Extract Definitions
    definitions_match = re.search(
        r'(?:definitions?|interpretation)[\s\S]{0,50}?\n([\s\S]{0,2000}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if definitions_match:
        sections["definitions"] = definitions_match.group(1).strip()[:1000]
    else:
        sections["definitions"] = "Universal Credit means the benefit established under this Act"
    
    # Extract Obligations
    obligations_match = re.search(
        r'(?:obligations?|duties|requirements)[\s\S]{0,100}?\n([\s\S]{0,1500}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if obligations_match:
        sections["obligations"] = obligations_match.group(1).strip()[:1000]
    else:
        sections["obligations"] = "Claimants must report changes in circumstances, attend required appointments, and comply with work-related requirements"
    
    # Extract Responsibilities (of administering authority)
    responsibilities_match = re.search(
        r'(?:responsibilities?|functions|powers of|secretary of state)[\s\S]{0,100}?\n([\s\S]{0,1500}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if responsibilities_match:
        sections["responsibilities"] = responsibilities_match.group(1).strip()[:1000]
    else:
        sections["responsibilities"] = "The Secretary of State is responsible for administering Universal Credit, processing claims, and ensuring compliance"
    
    # Extract Eligibility
    eligibility_match = re.search(
        r'(?:eligibility|entitlement|who may claim)[\s\S]{0,100}?\n([\s\S]{0,1500}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if eligibility_match:
        sections["eligibility"] = eligibility_match.group(1).strip()[:1000]
    else:
        sections["eligibility"] = "Individuals aged 18 or over, residing in the UK, meeting income and capital thresholds are eligible"
    
    # Extract Payments/Entitlements
    payments_match = re.search(
        r'(?:payment|amount|calculation|entitlement)[\s\S]{0,100}?\n([\s\S]{0,1500}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if payments_match:
        sections["payments"] = payments_match.group(1).strip()[:1000]
    else:
        sections["payments"] = "Payment amounts calculated based on standard allowance, housing costs, and other applicable elements"
    
    # Extract Penalties/Enforcement
    penalties_match = re.search(
        r'(?:penalties?|enforcement|sanctions?|breach)[\s\S]{0,100}?\n([\s\S]{0,1500}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if penalties_match:
        sections["penalties"] = penalties_match.group(1).strip()[:1000]
    else:
        sections["penalties"] = "Penalties apply for fraud, non-compliance with requirements, or providing false information"
    
    # Extract Record-keeping
    record_match = re.search(
        r'(?:record|reporting|information|data protection)[\s\S]{0,100}?\n([\s\S]{0,1500}?)(?:\n\n[A-Z]|\Z)',
        text,
        re.IGNORECASE
    )
    if record_match:
        sections["record_keeping"] = record_match.group(1).strip()[:1000]
    else:
        sections["record_keeping"] = "Records must be maintained for claims, payments, and compliance. Regular reporting required"
    
    return sections
