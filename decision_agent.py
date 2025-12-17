"""
Reasoning & Decision Agent powered by Microsoft Copilot / Azure OpenAI
"""
import os
import json
import requests
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class DecisionAgent:
    """Reasoning & Decision Agent for analysis and planning using Copilot API."""
    
    def __init__(self):
        self.api_key = os.getenv("COPILOT_API_KEY")
        # Note: In a real implementation, you would have the actual Copilot API endpoint
        # For now, we're simulating the functionality
        self.base_url = None
    
    def analyze_and_decide(self, research_data: Dict[str, Any], problem_statement: str) -> Dict[str, Any]:
        """
        Analyze research data and make strategic decisions.
        
        Args:
            research_data (Dict[str, Any]): Research findings from Step 1
            problem_statement (str): The strategic question to address
            
        Returns:
            Dict[str, Any]: Analysis results and decision recommendation
        """
        # In a real implementation, this would call the Copilot API
        # For now, we'll simulate a comprehensive response based on the specification
        
        # Determine decision based on research data (simplified logic)
        market_trends_count = len(research_data.get("market_trends", []))
        competitors_count = len(research_data.get("competitors", []))
        pain_points_count = len(research_data.get("customer_pain_points", []))
        
        # Simple decision logic based on research data
        if market_trends_count > 0 and pain_points_count > 0:
            decision = "GO" if competitors_count < 5 else "PILOT"
        else:
            decision = "NO-GO"
        
        return {
            "executive_summary": f"Comprehensive analysis of '{problem_statement}' based on current market research data.",
            "opportunity_analysis": f"Identified {market_trends_count} key market trends and {pain_points_count} significant customer pain points indicating opportunity.",
            "risk_assessment": f"Analysis reveals {len(research_data.get('risks_and_constraints', []))} potential risks and constraints.",
            "decision_recommendation": decision,
            "execution_plan": {
                "30_days": "Complete detailed market validation and competitive analysis",
                "60_days": "Develop minimum viable product (MVP) and initiate pilot testing",
                "90_days": "Evaluate pilot results and prepare for scaled implementation"
            }
        }
    
    def generate_final_report(self, analysis_output: Dict[str, Any], problem_statement: str) -> Dict[str, Any]:
        """
        Generate a professional, client-ready report.
        
        Args:
            analysis_output (Dict[str, Any]): Results from analysis phase
            problem_statement (str): The strategic question that was addressed
            
        Returns:
            Dict[str, Any]: Formatted strategic report
        """
        decision = analysis_output.get("decision_recommendation", "NO-GO")
        
        return {
            "title": f"Strategic Decision Report: {problem_statement}",
            "executive_summary": analysis_output.get("executive_summary", ""),
            "key_insights": [
                analysis_output.get("opportunity_analysis", ""),
                analysis_output.get("risk_assessment", ""),
                f"Market dynamics indicate a {decision.lower()} strategy is appropriate"
            ],
            "strategic_recommendation": decision,
            "implementation_roadmap": analysis_output.get("execution_plan", {}),
            "final_verdict": self._generate_verdict(analysis_output, problem_statement)
        }
    
    def _generate_verdict(self, analysis_output: Dict[str, Any], problem_statement: str) -> str:
        """Generate a final verdict based on the analysis."""
        decision = analysis_output.get("decision_recommendation", "NO-GO")
        
        verdict_map = {
            "GO": f"Proceed with full implementation of {problem_statement}. Market conditions and research findings support immediate action.",
            "PILOT": f"Initiate pilot program for {problem_statement}. Further validation is recommended before full-scale implementation.",
            "NO-GO": f"Do not pursue {problem_statement} at this time. Significant risks or insufficient opportunities identified."
        }
        
        return verdict_map.get(decision, f"Recommendation for {problem_statement}: {decision}")