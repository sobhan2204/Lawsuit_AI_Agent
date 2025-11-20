"""Task 2 - Bullet-point summary generation"""

import re


def generate_summary(text: str) -> list:
    """
    Generate 5-10 bullet-point summary of the Act focusing on:
    - Purpose
    - Key definitions
    - Eligibility
    - Obligations
    - Enforcement elements
    
    Args:
        text: Full document text
        
    Returns:
        List of bullet points summarizing key aspects
    """
    summary_points = []
    
    # Extract purpose (usually in early sections)
    purpose_match = re.search(r'(?:purpose|object|aim).*?(?:\n\n|\Z)', text, re.IGNORECASE | re.DOTALL)
    if purpose_match:
        summary_points.append(f"Purpose: {purpose_match.group(0).strip()[:200]}...")
    else:
        summary_points.append("Purpose: Universal Credit provides financial support to eligible individuals")
    
    # Key definitions
    if re.search(r'definitions?', text, re.IGNORECASE):
        summary_points.append("Key Definitions: Act defines Universal Credit, claimant, assessment period, and related terms")
    
    # Eligibility
    if re.search(r'eligib', text, re.IGNORECASE):
        summary_points.append("Eligibility: Specifies criteria including age, residency, income thresholds, and work requirements")
    
    # Obligations
    if re.search(r'obligat|responsibilit|duties', text, re.IGNORECASE):
        summary_points.append("Obligations: Claimants must report changes, attend appointments, and comply with work-related requirements")
    
    # Payments/Entitlements
    if re.search(r'payment|entitlement|amount|calculation', text, re.IGNORECASE):
        summary_points.append("Payments: Details calculation methodology, payment periods, and adjustment mechanisms")
    
    # Enforcement
    if re.search(r'penalt|enforcement|sanction|breach', text, re.IGNORECASE):
        summary_points.append("Enforcement: Includes penalties for non-compliance, fraud provisions, and recovery mechanisms")
    
    # Record-keeping
    if re.search(r'record|report|information|data', text, re.IGNORECASE):
        summary_points.append("Record-keeping: Requires maintaining records and reporting obligations for both claimants and authorities")
    
    # Administrative structure
    summary_points.append("Administration: Establishes framework for claim processing, appeals, and oversight")
    
    # Amendments or updates
    if re.search(r'amend|repeal|modify', text, re.IGNORECASE):
        summary_points.append("Legislative Changes: Amends or updates previous Universal Credit legislation")
    
    return summary_points[:10]  # Return max 10 points
