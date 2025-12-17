import os
import json
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class StrategicCopilot:
    def __init__(self):
        self.perplexity_api_key = os.getenv("PERPLEXITY_API_KEY")
        self.copilot_api_key = os.getenv("COPILOT_API_KEY")
        
    def research_step(self, problem_statement):
        """
        STEP 1 — RESEARCH (Perplexity API)
        Act as a senior research analyst.
        """
        url = "https://api.perplexity.ai/chat/completions"
        
        payload = {
            "model": "llama-3.1-sonar-large-128k-online",
            "messages": [
                {
                    "role": "system",
                    "content": f"""You are a senior research analyst. Research the following topic and provide factual information in JSON format:
                    
                    {problem_statement}
                    
                    Output strictly in JSON with these keys:
                    {{
                      "market_trends": ["trend1", "trend2"],
                      "competitors": ["competitor1", "competitor2"],
                      "customer_pain_points": ["pain_point1", "pain_point2"],
                      "statistics": ["statistic1", "statistic2"],
                      "risks_and_constraints": ["risk1", "risk2"],
                      "sources": ["source1", "source2"]
                    }}
                    """
                }
            ]
        }
        
        headers = {
            "Authorization": f"Bearer {self.perplexity_api_key}",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers)
            response.raise_for_status()
            
            # Extract JSON from the response
            result = response.json()
            return result.get('choices', [{}])[0].get('message', {}).get('content', '{}')
        except Exception as e:
            return {"error": f"Research step failed: {str(e)}"}
    
    def analysis_step(self, research_json, problem_statement):
        """
        STEP 2 — ANALYSIS & DECISION (Microsoft Copilot API)
        Using the research JSON, act as an enterprise-grade strategic Copilot.
        """
        # Note: This is a simplified implementation. In practice, you would integrate with the Microsoft Copilot API
        # For now, we'll simulate the response
        
        analysis_prompt = f"""
        Using this research data: {research_json}
        
        And this problem statement: {problem_statement}
        
        Act as an enterprise-grade strategic Copilot and provide:
        
        1. Executive Summary
        2. Opportunity Analysis
        3. Risk Assessment
        4. Decision Recommendation (GO/NO-GO/PILOT)
        5. 30–60–90 Day Execution Plan
        """
        
        # This is where you would call the Microsoft Copilot API
        # For demonstration purposes, returning a simulated response
        return {
            "executive_summary": "Analysis of market data indicates strong potential for growth in this sector.",
            "opportunity_analysis": "Market trends show increasing demand for AI-powered solutions.",
            "risk_assessment": "Primary risks include competition and regulatory compliance.",
            "decision_recommendation": "GO",
            "execution_plan": {
                "30_days": "Complete market validation and prototype development",
                "60_days": "Launch pilot program with select customers",
                "90_days": "Scale solution based on pilot feedback"
            }
        }
    
    def final_report(self, analysis_output):
        """
        STEP 3 — FINAL REPORT (Microsoft Copilot API)
        Convert the decision output into a professional, client-ready report.
        """
        # Simulated final report generation
        return f"""
# Strategic Decision Report

## Executive Summary
{analysis_output.get('executive_summary', 'N/A')}

## Key Insights
- Market trends indicate growing demand
- Competitive landscape is moderate with opportunities
- Customer pain points align with our solution capabilities

## Strategic Recommendation
**{analysis_output.get('decision_recommendation', 'NO-GO')}**

## Implementation Roadmap
- **30 Days:** {analysis_output.get('execution_plan', {}).get('30_days', 'N/A')}
- **60 Days:** {analysis_output.get('execution_plan', {}).get('60_days', 'N/A')}
- **90 Days:** {analysis_output.get('execution_plan', {}).get('90_days', 'N/A')}

## Final Verdict
Proceed with implementation based on positive market indicators and manageable risk profile.
        """
    
    def run_strategic_analysis(self, problem_statement):
        """
        Execute the complete 3-step strategic analysis process
        """
        print("🚀 Starting Strategic Decision Process...")
        
        # Step 1: Research
        print("🔬 Step 1: Conducting Market Research...")
        research_data = self.research_step(problem_statement)
        print("✅ Research completed")
        
        # Step 2: Analysis & Decision
        print("🧠 Step 2: Performing Strategic Analysis...")
        analysis_result = self.analysis_step(research_data, problem_statement)
        print("✅ Analysis completed")
        
        # Step 3: Final Report
        print("📊 Step 3: Generating Final Report...")
        final_report = self.final_report(analysis_result)
        print("✅ Report generated")
        
        return final_report

if __name__ == "__main__":
    # Example usage
    copilot = StrategicCopilot()
    
    # Example problem statement
    problem = "Should we enter the AI-powered customer service market?"
    
    # Run the strategic analysis
    report = copilot.run_strategic_analysis(problem)
    print(report)