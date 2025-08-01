"""
Academic Research Agents Module
"""

from .literature_agent import LiteratureAgent
from .appraisal_agent import CriticalAppraisalAgent
from .data_analysis_agent import DataAnalysisAgent
from .writing_agent import AcademicWritingAgent
from .citation_agent import CitationAgent
from .editing_agent import ReviewEditingAgent
from .research_design_agent import ResearchDesignAgent
from .coordinator_agent import CoordinatorAgent

__all__ = [
    "LiteratureAgent",
    "CriticalAppraisalAgent",
    "DataAnalysisAgent", 
    "AcademicWritingAgent",
    "CitationAgent",
    "ReviewEditingAgent",
    "ResearchDesignAgent",
    "CoordinatorAgent"
]