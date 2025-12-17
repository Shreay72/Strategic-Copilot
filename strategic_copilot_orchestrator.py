"""
Main orchestrator for the AI Strategic Decision Copilot
"""
import json
from research_agent import ResearchAgent
from decision_agent import DecisionAgent
from typing import Dict, Any

class StrategicCopilotOrchestrator:
    """Orchestrator for the dual-agent strategic decision system."""
    
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.decision_agent = DecisionAgent()
    
    def execute_strategic_analysis(self, problem_statement: str) -> Dict[str, Any]:
        """
        Execute the complete 3-step strategic analysis process.
        
        Args:
            problem_statement (str): The strategic question to analyze
            
        Returns:
            Dict[str, Any]: Final strategic report
        """
        print("🚀 Starting Strategic Decision Process...")
        
        # STEP 1 — RESEARCH (Perplexity API)
        print("🔍 Step 1: Conducting Market Research...")
        research_data = self.research_agent.conduct_research(problem_statement)
        print("✅ Research completed")
        
        # Display research results
        print("\n📋 Research Results:")
        print(json.dumps(research_data, indent=2))
        
        # STEP 2 — ANALYSIS & DECISION (Microsoft Copilot API)
        print("\n🧠 Step 2: Performing Strategic Analysis...")
        analysis_result = self.decision_agent.analyze_and_decide(research_data, problem_statement)
        print("✅ Analysis completed")
        
        # Display analysis results
        print("\n📊 Analysis Results:")
        print(json.dumps(analysis_result, indent=2))
        
        # STEP 3 — FINAL REPORT (Microsoft Copilot API)
        print("\n📈 Step 3: Generating Final Report...")
        final_report = self.decision_agent.generate_final_report(analysis_result, problem_statement)
        print("✅ Report generated")
        
        return final_report
    
    def print_report(self, report: Dict[str, Any]):
        """Print the final report in a formatted manner."""
        print("\n" + "="*60)
        print(f"📄 {report.get('title', 'Strategic Decision Report')}")
        print("="*60)
        
        print(f"\n📝 EXECUTIVE SUMMARY")
        print(f"   {report.get('executive_summary', 'N/A')}")
        
        print(f"\n🔍 KEY INSIGHTS")
        for i, insight in enumerate(report.get('key_insights', []), 1):
            print(f"   {i}. {insight}")
        
        print(f"\n✅ STRATEGIC RECOMMENDATION")
        print(f"   **{report.get('strategic_recommendation', 'NO-GO')}**")
        
        print(f"\n🚀 IMPLEMENTATION ROADMAP")
        roadmap = report.get('implementation_roadmap', {})
        for timeframe, action in roadmap.items():
            print(f"   • {timeframe.replace('_', ' ').title()}: {action}")
        
        print(f"\n🎯 FINAL VERDICT")
        print(f"   {report.get('final_verdict', 'No verdict provided')}")
        
        print("\n" + "="*60)

def main():
    """Main function to demonstrate the Strategic Copilot."""
    # Initialize the orchestrator
    copilot = StrategicCopilotOrchestrator()
    
    # Example problem statement
    problem = "Should we enter the AI-powered personal finance management market?"
    
    # Execute the strategic analysis
    report = copilot.execute_strategic_analysis(problem)
    
    # Print the formatted report
    copilot.print_report(report)

if __name__ == "__main__":
    main()