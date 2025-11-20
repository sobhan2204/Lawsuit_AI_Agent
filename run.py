"""Main entry point for the Universal Credit Agent"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.agent import UniversalCreditAgent


def main():
    """Run the Universal Credit Agent pipeline"""
    print("=" * 60)
    print("NIYAMR AI - Universal Credit Act 2025 Analysis")
    print("Tasks 1-4: Extract, Summarize, Parse, and Rule Check")
    print("=" * 60)
    
    # Define paths
    base_dir = Path(__file__).parent
    pdf_path = base_dir / "data" / "ukpga_20250022_en.pdf"
    output_path = base_dir / "output" / "final_output.json"
    
    # Check if PDF exists
    if not pdf_path.exists():
        print(f"\n❌ ERROR: PDF file not found!")
        print(f"Expected location: {pdf_path}")
        print(f"\nPlease:")
        print(f"1. Create the 'data' directory if it doesn't exist")
        print(f"2. Place your PDF file in the data/ directory")
        return
    
    # Create output directory if it doesn't exist
    output_path.parent.mkdir(exist_ok=True)
    
    # Initialize agent
    agent = UniversalCreditAgent(str(pdf_path))
    
    # Run pipeline (Tasks 1-4)
    print("\nStarting analysis pipeline...\n")
    results = agent.run_pipeline()
    
    # Save results
    agent.save_output(results, str(output_path))
    
    # Print summary
    print("\n" + "=" * 60)
    print("SUMMARY OF RESULTS")
    print("=" * 60)
    print(f"\n📝 Summary Points: {len(results['summary'])}")
    for i, point in enumerate(results['summary'], 1):
        print(f"  {i}. {point[:80]}...")
    
    print(f"\n📚 Sections Extracted: {len(results['sections'])}")
    for key in results['sections'].keys():
        status = "✓" if results['sections'][key] else "✗"
        print(f"  {status} {key.replace('_', ' ').title()}")
    
    print(f"\n✅ Rule Checks:")
    for rule in results['rule_checks']:
        status_icon = "✓" if rule['status'] == 'pass' else "✗"
        print(f"  {status_icon} {rule['rule']} - {rule['status'].upper()} ({rule['confidence']}%)")
    
    print("\n" + "=" * 60)
    print("Analysis Complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
