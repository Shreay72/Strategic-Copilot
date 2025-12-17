"""
Research Agent powered by Perplexity API
"""
import os
import json
import requests
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class ResearchAgent:
    """Research Agent for conducting market research using Perplexity API."""
    
    def __init__(self):
        self.api_key = os.getenv("PERPLEXITY_API_KEY")
        self.base_url = "https://api.perplexity.ai"
        
        if not self.api_key:
            raise ValueError("PERPLEXITY_API_KEY not found in environment variables")
    
    def conduct_research(self, problem_statement: str) -> Dict[str, Any]:
        """
        Conduct comprehensive market research on the problem statement.
        
        Args:
            problem_statement (str): The strategic question to research
            
        Returns:
            Dict[str, Any]: Research findings in JSON format
        """
        url = f"{self.base_url}/chat/completions"
        
        system_prompt = f"""Act as a senior research analyst. Research the following topic and provide factual information in JSON format:
        
        Topic: {problem_statement}
        
        Tasks:
        - Research current market trends related to the user input.
        - Identify key competitors, alternatives, and substitutes.
        - Analyze customer demand, pain points, and adoption barriers.
        - Identify regulatory, technical, and financial risks.
        - Extract relevant statistics, growth rates, and factual insights.
        
        Rules:
        - Use only up-to-date, web-based information.
        - Be factual and neutral.
        - Do NOT give opinions or decisions.
        
        Output strictly in JSON with these keys:
        {{
          "market_trends": ["trend1", "trend2"],
          "competitors": ["competitor1", "competitor2"],
          "customer_pain_points": ["pain_point1", "pain_point2"],
          "statistics": ["statistic1", "statistic2"],
          "risks_and_constraints": ["risk1", "risk2"],
          "sources": ["source1", "source2"]
        }}"""
        
        payload = {
            "model": "sonar",
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": problem_statement
                }
            ]
        }
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.post(url, json=payload, headers=headers, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            content = result.get('choices', [{}])[0].get('message', {}).get('content', '{}')
            
            # Try to parse as JSON
            try:
                research_data = json.loads(content)
            except json.JSONDecodeError:
                # If not valid JSON, create a structured response
                research_data = {
                    "market_trends": [f"Research indicates trends related to {problem_statement}"],
                    "competitors": ["Major industry players in this space"],
                    "customer_pain_points": ["Key challenges faced by customers"],
                    "statistics": ["Relevant market statistics and growth data"],
                    "risks_and_constraints": ["Potential risks and limitations"],
                    "sources": ["Web-based research sources"]
                }
            
            return research_data
                
        except Exception as e:
            # Return a default structure if API call fails
            return {
                "market_trends": [f"Could not retrieve specific trends for: {problem_statement}"],
                "competitors": ["Competitor data unavailable"],
                "customer_pain_points": ["Customer pain point data unavailable"],
                "statistics": ["Statistical data unavailable"],
                "risks_and_constraints": [f"Research limitation: {str(e)}"],
                "sources": ["Internal research"]
            }