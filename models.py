"""
Data models for the Strategic Copilot system.
"""

from dataclasses import dataclass
from typing import List, Dict, Optional
from enum import Enum

class Decision(Enum):
    GO = "GO"
    NO_GO = "NO-GO"
    PILOT = "PILOT"

@dataclass
class ResearchData:
    """Data structure for research findings."""
    market_trends: List[str]
    competitors: List[str]
    customer_pain_points: List[str]
    statistics: List[str]
    risks_and_constraints: List[str]
    sources: List[str]

@dataclass
class AnalysisResult:
    """Data structure for strategic analysis."""
    executive_summary: str
    opportunity_analysis: str
    risk_assessment: str
    decision_recommendation: Decision
    execution_plan: Dict[str, str]

@dataclass
class StrategicReport:
    """Data structure for final strategic report."""
    title: str
    executive_summary: str
    key_insights: List[str]
    strategic_recommendation: Decision
    implementation_roadmap: Dict[str, str]
    final_verdict: str

def research_data_from_dict(data: dict) -> ResearchData:
    """Create ResearchData object from dictionary."""
    return ResearchData(
        market_trends=data.get("market_trends", []),
        competitors=data.get("competitors", []),
        customer_pain_points=data.get("customer_pain_points", []),
        statistics=data.get("statistics", []),
        risks_and_constraints=data.get("risks_and_constraints", []),
        sources=data.get("sources", [])
    )

def analysis_result_from_dict(data: dict) -> AnalysisResult:
    """Create AnalysisResult object from dictionary."""
    decision_str = data.get("decision_recommendation", "NO-GO")
    try:
        decision = Decision(decision_str.upper().replace("-", "_"))
    except ValueError:
        decision = Decision.NO_GO
    
    return AnalysisResult(
        executive_summary=data.get("executive_summary", ""),
        opportunity_analysis=data.get("opportunity_analysis", ""),
        risk_assessment=data.get("risk_assessment", ""),
        decision_recommendation=decision,
        execution_plan=data.get("execution_plan", {})
    )