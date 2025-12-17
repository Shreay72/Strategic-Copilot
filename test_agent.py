import os
import sys
from strategic_copilot import StrategicCopilot

def main():
    # Initialize the Strategic Copilot
    copilot = StrategicCopilot()
    
    # Get problem statement from user input or use default
    if len(sys.argv) > 1:
        problem_statement = " ".join(sys.argv[1:])
    else:
        problem_statement = "Should we invest in developing an AI-powered personal finance management tool targeting millennials?"
    
    print(f"Analyzing: {problem_statement}")
    print("="*50)
    
    # Run the strategic analysis
    report = copilot.run_strategic_analysis(problem_statement)
    print(report)

if __name__ == "__main__":
    main()