"""
Test script for the Enhanced Strategic Copilot
"""
import sys
import json
from enhanced_strategic_copilot import EnhancedStrategicCopilot

def main():
    """Test the Enhanced Strategic Copilot with various scenarios."""
    copilot = EnhancedStrategicCopilot()
    
    # Test case 1: Basic question
    print("🧪 Test Case 1: Basic Strategic Question")
    print("-" * 50)
    
    basic_report = copilot.execute_full_analysis(
        problem_statement="Should we invest in AI-powered customer service chatbots?"
    )
    
    print(f"✅ Decision: {basic_report['decision_and_justification']['recommendation']}")
    print(f"📝 Summary: {basic_report['executive_summary'][:100]}...")
    
    # Test case 2: Full parameter question
    print("\n🧪 Test Case 2: Full Parameter Strategic Question")
    print("-" * 50)
    
    full_report = copilot.execute_full_analysis(
        problem_statement="Should we develop a mobile app for our restaurant business?",
        target_market="Restaurant and Food Service",
        geography="United States",
        budget_range="$100K-$500K",
        time_horizon="6-12 months",
        risk_appetite="Low"
    )
    
    print(f"✅ Decision: {full_report['decision_and_justification']['recommendation']}")
    print(f"📈 Opportunity Score: {full_report['strategic_analysis']['opportunity_score']}/100")
    print(f"📝 Summary: {full_report['executive_summary'][:100]}...")
    
    # Test case 3: Another example
    print("\n🧪 Test Case 3: Technology Investment Question")
    print("-" * 50)
    
    tech_report = copilot.execute_full_analysis(
        problem_statement="Should we migrate our infrastructure to cloud-based solutions?",
        target_market="Enterprise Software",
        geography="Global",
        budget_range="$1M-$5M",
        time_horizon="18-24 months",
        risk_appetite="High"
    )
    
    print(f"✅ Decision: {tech_report['decision_and_justification']['recommendation']}")
    print(f"📈 Opportunity Score: {tech_report['strategic_analysis']['opportunity_score']}/100")
    print(f"📝 Summary: {tech_report['executive_summary'][:100]}...")
    
    print("\n🎉 All tests completed successfully!")

if __name__ == "__main__":
    main()