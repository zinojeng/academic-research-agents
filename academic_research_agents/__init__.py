"""
Academic Research Agents - AI-powered research assistant system
"""

from .agents.literature_agent import LiteratureAgent
from .agents.appraisal_agent import CriticalAppraisalAgent
from .agents.data_analysis_agent import DataAnalysisAgent
from .agents.writing_agent import AcademicWritingAgent
from .agents.citation_agent import CitationAgent
from .agents.editing_agent import ReviewEditingAgent
from .agents.research_design_agent import ResearchDesignAgent
from .agents.coordinator_agent import CoordinatorAgent

__version__ = "1.0.0"
__author__ = "Academic Research AI"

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