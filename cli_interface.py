"""
Command-line interface for the Enhanced Strategic Copilot
"""
import sys
import argparse
from enhanced_strategic_copilot import EnhancedStrategicCopilot

def main():
    """Main CLI interface for the Enhanced Strategic Copilot."""
    parser = argparse.ArgumentParser(description='Enhanced Strategic Copilot - AI-powered strategic decision making')
    parser.add_argument('question', nargs='*', help='Strategic question to analyze')
    parser.add_argument('--target-market', help='Target market for the analysis')
    parser.add_argument('--geography', help='Geography for the analysis')
    parser.add_argument('--budget', help='Budget range for the initiative')
    parser.add_argument('--time-horizon', help='Time horizon for implementation')
    parser.add_argument('--risk-appetite', choices=['Low', 'Medium', 'High'], help='Risk appetite level')
    
    args = parser.parse_args()
    
    # If no question provided, show help
    if not args.question:
        parser.print_help()
        return
    
    # Join the question words into a single string
    question = ' '.join(args.question)
    
    # Initialize the copilot
    copilot = EnhancedStrategicCopilot()
    
    print("🤖 Enhanced Strategic Copilot")
    print("=" * 50)
    print(f"Question: {question}")
    if args.target_market:
        print(f"Target Market: {args.target_market}")
    if args.geography:
        print(f"Geography: {args.geography}")
    if args.budget:
        print(f"Budget: {args.budget}")
    if args.time_horizon:
        print(f"Time Horizon: {args.time_horizon}")
    if args.risk_appetite:
        print(f"Risk Appetite: {args.risk_appetite}")
    print("=" * 50)
    
    # Execute the analysis
    try:
        report = copilot.execute_full_analysis(
            problem_statement=question,
            target_market=args.target_market,
            geography=args.geography,
            budget_range=args.budget,
            time_horizon=args.time_horizon,
            risk_appetite=args.risk_appetite
        )
        
        # Print the results
        print(f"\n📄 {report['title_page']['title']}")
        print("=" * 50)
        print(f"\n📝 EXECUTIVE SUMMARY")
        print(f"   {report['executive_summary']}")
        
        print(f"\n🔍 MARKET HIGHLIGHTS")
        if report['market_highlights']['key_trends']:
            print(f"   Key Trends:")
            for i, trend in enumerate(report['market_highlights']['key_trends'][:3], 1):
                print(f"     {i}. {trend}")
        if report['market_highlights']['competitive_insights']:
            print(f"   Competitive Insights:")
            for i, insight in enumerate(report['market_highlights']['competitive_insights'][:3], 1):
                print(f"     {i}. {insight}")
        
        print(f"\n✅ STRATEGIC DECISION")
        print(f"   Recommendation: {report['decision_and_justification']['recommendation']}")
        print(f"   Rationale: {report['decision_and_justification']['rationale']}")
        
        print(f"\n📈 OPPORTUNITY SCORE")
        print(f"   {report['strategic_analysis']['opportunity_score']}/100")
        
        print(f"\n🚀 EXECUTION ROADMAP")
        roadmap = report['execution_roadmap']['execution_roadmap']
        for timeframe, action in roadmap.items():
            print(f"   • {timeframe.replace('_', ' ').title()}: {action}")
        
        print(f"\n🎯 FINAL VERDICT")
        print(f"   {report['final_verdict']}")
        
    except Exception as e:
        print(f"❌ Error during analysis: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()