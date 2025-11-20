"""Orchestrates entire pipeline"""

import json
from pathlib import Path
from .extractor import extract_text_from_pdf
from .summarizer import generate_summary
from .section_parser import parse_sections
from .rule_checker import check_rules


class UniversalCreditAgent:
    """Main agent to orchestrate the UC analysis pipeline"""
    
    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.extracted_text = None
        self.summary = None
        self.sections = None
        
    def run_pipeline(self) -> dict:
        """
        Run complete analysis pipeline for Tasks 1-4.
        
        Returns:
            Complete analysis results
        """
        # Task 1: Extract text
        print("Task 1: Extracting text from PDF...")
        self.extracted_text = extract_text_from_pdf(self.pdf_path)
        print(f"✓ Extracted {len(self.extracted_text)} characters")
        
        # Task 2: Generate summary (5-10 bullet points)
        print("\nTask 2: Generating summary...")
        self.summary = generate_summary(self.extracted_text)
        print(f"✓ Generated {len(self.summary)} bullet points")
        
        # Task 3: Parse sections
        print("\nTask 3: Parsing legislative sections...")
        self.sections = parse_sections(self.extracted_text)
        print(f"✓ Extracted {len(self.sections)} sections")
        
        # Task 4: Check rules
        print("\nTask 4: Applying 6 rule checks...")
        rule_results = check_rules(self.extracted_text, self.sections)
        passed = sum(1 for r in rule_results if r["status"] == "pass")
        print(f"✓ Completed rule checks: {passed}/6 passed")
        
        return {
            "summary": self.summary,
            "sections": self.sections,
            "rule_checks": rule_results
        }
    
    def save_output(self, results: dict, output_path: str):
        """Save results to JSON file"""
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\n✓ Results saved to: {output_path}")
