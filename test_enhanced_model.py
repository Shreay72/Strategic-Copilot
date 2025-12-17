"""
Test script for the enhanced Strategic Copilot model
"""
import sys
from strategic_copilot_orchestrator import StrategicCopilotOrchestrator

def main():
    """Test the enhanced Strategic Copilot model."""
    # Initialize the orchestrator
    copilot = StrategicCopilotOrchestrator()
    
    # Get problem statement from command line or use default
    if len(sys.argv) > 1:
        problem_statement = " ".join(sys.argv[1:])
    else:
        problem_statement = "Should we invest in developing an AI-powered healthcare diagnostics platform?"
    
    print(f"🤖 Testing Enhanced Strategic Copilot Model")
    print(f"💭 Problem Statement: {problem_statement}")
    print("-" * 60)
    
    # Execute the strategic analysis
    try:
        report = copilot.execute_strategic_analysis(problem_statement)
        
        # Print the formatted report
        copilot.print_report(report)
        
        print("\n✅ Enhanced Strategic Copilot test completed successfully!")
        
    except Exception as e:
        print(f"❌ Error during strategic analysis: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()