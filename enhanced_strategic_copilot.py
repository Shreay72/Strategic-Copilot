"""
Enhanced AI Strategic Intelligence & Decision Copilot
Designed for executive-level decision-making with 4-phase approach
"""
import json
from typing import Dict, Any, Optional
from research_agent import ResearchAgent
from decision_agent import DecisionAgent

class EnhancedStrategicCopilot:
    """Enhanced Strategic Copilot with 4-phase executive decision framework."""
    
    def __init__(self):
        self.research_agent = ResearchAgent()
        self.decision_agent = DecisionAgent()
    
    def phase_1_market_intelligence(self, problem_statement: str, 
                                  target_market: Optional[str] = None,
                                  geography: Optional[str] = None) -> Dict[str, Any]:
        """
        PHASE 1 — MARKET & ENVIRONMENT INTELLIGENCE (Perplexity API)
        """
        print("🔍 Phase 1: Conducting Market & Environment Intelligence...")
        
        # Enhance the problem statement with additional context
        enhanced_statement = problem_statement
        if target_market or geography:
            context_parts = []
            if target_market:
                context_parts.append(f"Target Market: {target_market}")
            if geography:
                context_parts.append(f"Geography: {geography}")
            enhanced_statement += f" ({'; '.join(context_parts)})"
        
        research_data = self.research_agent.conduct_research(enhanced_statement)
        print("✅ Phase 1 completed")
        return research_data
    
    def phase_2_strategic_analysis(self, research_data: Dict[str, Any], 
                                  problem_statement: str,
                                  budget_range: Optional[str] = None,
                                  time_horizon: Optional[str] = None,
                                  risk_appetite: Optional[str] = None) -> Dict[str, Any]:
        """
        PHASE 2 — STRATEGIC ANALYSIS & DECISION INTELLIGENCE (Microsoft Copilot)
        """
        print("🧠 Phase 2: Performing Strategic Analysis & Decision Intelligence...")
        
        # Enhance the analysis with optional inputs
        enhanced_statement = problem_statement
        if budget_range or time_horizon or risk_appetite:
            context_parts = []
            if budget_range:
                context_parts.append(f"Budget: {budget_range}")
            if time_horizon:
                context_parts.append(f"Time Horizon: {time_horizon}")
            if risk_appetite:
                context_parts.append(f"Risk Appetite: {risk_appetite}")
            enhanced_statement += f" [{', '.join(context_parts)}]"
        
        analysis_result = self.decision_agent.analyze_and_decide(research_data, enhanced_statement)
        print("✅ Phase 2 completed")
        return analysis_result
    
    def phase_3_execution_strategy(self, analysis_result: Dict[str, Any], 
                                  problem_statement: str) -> Dict[str, Any]:
        """
        PHASE 3 — EXECUTION STRATEGY & ROADMAP (Microsoft Copilot)
        """
        print("🚀 Phase 3: Developing Execution Strategy & Roadmap...")
        
        # In a full implementation, this would generate detailed execution plans
        # For now, we'll enhance the existing execution plan
        execution_strategy = {
            "strategic_objectives": [
                f"Address core challenge identified in: {problem_statement}",
                "Leverage market opportunities identified in research",
                "Mitigate key risks and constraints"
            ],
            "execution_roadmap": analysis_result.get("execution_plan", {}),
            "resource_requirements": [
                "Cross-functional team with market research capabilities",
                "Technology infrastructure for implementation",
                "Financial resources aligned with budget considerations"
            ],
            "kpis": [
                "Decision implementation progress milestones",
                "Market response indicators",
                "Financial performance metrics"
            ],
            "risk_indicators": [
                "Market condition changes",
                "Competitive response dynamics",
                "Resource availability shifts"
            ]
        }
        print("✅ Phase 3 completed")
        return execution_strategy
    
    def phase_4_executive_reporting(self, research_data: Dict[str, Any],
                                   analysis_result: Dict[str, Any],
                                   execution_strategy: Dict[str, Any],
                                   problem_statement: str) -> Dict[str, Any]:
        """
        PHASE 4 — EXECUTIVE COMMUNICATION & REPORTING (Microsoft Copilot)
        """
        print("📈 Phase 4: Generating Executive Report...")
        
        executive_report = {
            "title_page": {
                "title": f"Strategic Intelligence Report: {problem_statement}",
                "date": "Generated on-demand",
                "prepared_for": "Executive Leadership Team"
            },
            "executive_summary": analysis_result.get("executive_summary", ""),
            "market_highlights": {
                "overview": research_data.get("market_trends", [])[:3],
                "key_trends": research_data.get("market_trends", [])[3:6],
                "competitive_insights": research_data.get("competitors", [])[:3]
            },
            "strategic_analysis": {
                "opportunity_score": self._calculate_opportunity_score(research_data),
                "feasibility_analysis": {
                    "market": "Based on research data trends and customer insights",
                    "financial": "Aligned with market sizing and growth projections",
                    "technical": "Considering current technology landscape",
                    "operational": "Based on implementation complexity factors"
                },
                "scenarios": self._generate_scenarios(research_data),
                "key_risks": research_data.get("risks_and_constraints", [])[:3]
            },
            "decision_and_justification": {
                "recommendation": analysis_result.get("decision_recommendation", "NO-GO"),
                "rationale": self._generate_rationale(research_data, analysis_result)
            },
            "execution_roadmap": execution_strategy,
            "risks_and_confidence": {
                "limitations": research_data.get("assumptions_and_data_gaps", ["Limited by available public data"]),
                "confidence_level": "Medium-High based on research depth and analytical consistency",
                "monitoring_indicators": execution_strategy.get("risk_indicators", [])
            },
            "final_verdict": analysis_result.get("decision_recommendation", "NO-GO")
        }
        print("✅ Phase 4 completed")
        return executive_report
    
    def _calculate_opportunity_score(self, research_data: Dict[str, Any]) -> int:
        """Calculate opportunity readiness score (0-100)."""
        # Simplified scoring logic based on research data
        trends_count = len(research_data.get("market_trends", []))
        pain_points_count = len(research_data.get("customer_pain_points", []))
        risks_count = len(research_data.get("risks_and_constraints", []))
        
        # Simple scoring algorithm
        score = min(100, (trends_count * 10) + (pain_points_count * 15) - (risks_count * 5))
        return max(0, score)
    
    def _generate_scenarios(self, research_data: Dict[str, Any]) -> Dict[str, Any]:
        """Generate best/base/worst case scenarios."""
        return {
            "best_case": "Market conditions align favorably with strong demand and minimal competition",
            "base_case": "Moderate market growth with existing competition and standard implementation challenges",
            "worst_case": "Market saturation, increased competition, and regulatory hurdles impact viability"
        }
    
    def _generate_rationale(self, research_data: Dict[str, Any], analysis_result: Dict[str, Any]) -> str:
        """Generate decision rationale."""
        decision = analysis_result.get("decision_recommendation", "NO-GO")
        trends_count = len(research_data.get("market_trends", []))
        risks_count = len(research_data.get("risks_and_constraints", []))
        
        rationales = {
            "GO": f"Recommended due to {trends_count} positive market trends and manageable risk profile.",
            "PILOT": f"Suggested to validate assumptions given mixed market signals and {risks_count} identified risks.",
            "NO-GO": f"Not advised due to significant risks outweighing {trends_count} market opportunities."
        }
        
        return rationales.get(decision, "Decision based on comprehensive market analysis and strategic evaluation.")
    
    def execute_full_analysis(self, problem_statement: str,
                             target_market: Optional[str] = None,
                             geography: Optional[str] = None,
                             budget_range: Optional[str] = None,
                             time_horizon: Optional[str] = None,
                             risk_appetite: Optional[str] = None) -> Dict[str, Any]:
        """
        Execute the complete 4-phase strategic intelligence process.
        """
        print("🚀 Starting Enhanced Strategic Intelligence Process...")
        print(f"📋 Problem Statement: {problem_statement}")
        
        # Phase 1: Market Intelligence
        research_data = self.phase_1_market_intelligence(
            problem_statement, target_market, geography
        )
        
        # Phase 2: Strategic Analysis
        analysis_result = self.phase_2_strategic_analysis(
            research_data, problem_statement, budget_range, time_horizon, risk_appetite
        )
        
        # Phase 3: Execution Strategy
        execution_strategy = self.phase_3_execution_strategy(
            analysis_result, problem_statement
        )
        
        # Phase 4: Executive Reporting
        executive_report = self.phase_4_executive_reporting(
            research_data, analysis_result, execution_strategy, problem_statement
        )
        
        print("🎉 Enhanced Strategic Intelligence Process Completed!")
        return executive_report

def main():
    """Main function to demonstrate the Enhanced Strategic Copilot."""
    # Initialize the enhanced copilot
    copilot = EnhancedStrategicCopilot()
    
    # Example with full parameters
    report = copilot.execute_full_analysis(
        problem_statement="Should we expand our e-commerce platform to include AI-powered personalized product recommendations?",
        target_market="E-commerce and Retail",
        geography="North America",
        budget_range="$500K-$2M",
        time_horizon="12-18 months",
        risk_appetite="Medium"
    )
    
    # Print a summary of the report
    print("\n" + "="*80)
    print(f"📄 {report['title_page']['title']}")
    print("="*80)
    print(f"\n📝 EXECUTIVE SUMMARY")
    print(f"   {report['executive_summary']}")
    
    print(f"\n🔍 MARKET HIGHLIGHTS")
    print(f"   Key Trends: {len(report['market_highlights']['key_trends'])} identified")
    print(f"   Competitive Landscape: {len(report['market_highlights']['competitive_insights'])} key players")
    
    print(f"\n✅ STRATEGIC DECISION")
    print(f"   Recommendation: {report['decision_and_justification']['recommendation']}")
    print(f"   Rationale: {report['decision_and_justification']['rationale']}")
    
    print(f"\n🎯 FINAL VERDICT")
    print(f"   {report['final_verdict']}")

if __name__ == "__main__":
    main()