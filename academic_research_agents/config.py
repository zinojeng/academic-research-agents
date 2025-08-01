"""
Configuration for Academic Research Agents
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
from enum import Enum
import os
from pathlib import Path

class AgentType(Enum):
    LITERATURE = "literature_review"
    APPRAISAL = "critical_appraisal"
    DATA_ANALYSIS = "data_analysis"
    WRITING = "academic_writing"
    CITATION = "citation_management"
    EDITING = "review_editing"
    RESEARCH_DESIGN = "research_design"
    COORDINATOR = "coordinator"

class WorkflowType(Enum):
    SYSTEMATIC_REVIEW = "systematic_review"
    META_ANALYSIS = "meta_analysis"
    LITERATURE_REVIEW = "literature_review"
    EMPIRICAL_RESEARCH = "empirical_research"
    METHODOLOGY_PAPER = "methodology_paper"
    CASE_STUDY = "case_study"
    CUSTOM = "custom"

@dataclass
class AgentCapability:
    """Defines a specific capability of an agent"""
    name: str
    description: str
    required_tools: List[str] = field(default_factory=list)
    optional_tools: List[str] = field(default_factory=list)

@dataclass
class AgentConfig:
    """Configuration for individual sub-agents"""
    name: str
    type: AgentType
    description: str
    capabilities: List[AgentCapability]
    max_concurrent_tasks: int = 5
    timeout_seconds: int = 3600
    retry_attempts: int = 3
    temperature: float = 0.7
    model_preference: str = "claude-3-opus"

@dataclass
class WorkflowStage:
    """Defines a stage in a research workflow"""
    name: str
    agent_type: AgentType
    required_inputs: List[str]
    expected_outputs: List[str]
    optional: bool = False
    parallel_with: Optional[List[str]] = None

# Agent Configurations
AGENT_CONFIGS = {
    AgentType.LITERATURE: AgentConfig(
        name="Literature Discovery & Review Agent",
        type=AgentType.LITERATURE,
        description="Searches, retrieves, and synthesizes academic literature",
        capabilities=[
            AgentCapability(
                "database_search",
                "Search academic databases",
                ["pubmed_api", "arxiv_api", "semantic_scholar_api"],
                ["google_scholar_scraper", "scopus_api"]
            ),
            AgentCapability(
                "pdf_processing",
                "Extract and parse PDF content",
                ["pdf_parser", "ocr_engine"],
                ["table_extractor", "figure_extractor"]
            ),
            AgentCapability(
                "summarization",
                "Summarize papers and create synthesis",
                ["llm_api", "text_summarizer"],
                ["keyword_extractor", "topic_modeler"]
            ),
            AgentCapability(
                "citation_network",
                "Analyze citation networks and find related work",
                ["citation_parser", "network_analyzer"],
                ["visualization_engine"]
            )
        ]
    ),
    
    AgentType.APPRAISAL: AgentConfig(
        name="Critical Appraisal Agent",
        type=AgentType.APPRAISAL,
        description="Evaluates research quality and methodology",
        capabilities=[
            AgentCapability(
                "bias_assessment",
                "Assess risk of bias in studies",
                ["bias_checklist", "quality_scorer"],
                ["cochrane_rob_tool"]
            ),
            AgentCapability(
                "methodology_review",
                "Evaluate study design and methods",
                ["method_classifier", "design_analyzer"],
                ["power_calculator"]
            ),
            AgentCapability(
                "evidence_grading",
                "Grade quality of evidence",
                ["grade_framework", "evidence_hierarchy"],
                ["certainty_assessor"]
            )
        ]
    ),
    
    AgentType.DATA_ANALYSIS: AgentConfig(
        name="Data Analysis Agent",
        type=AgentType.DATA_ANALYSIS,
        description="Performs statistical analysis and data visualization",
        capabilities=[
            AgentCapability(
                "statistical_analysis",
                "Conduct statistical tests and analyses",
                ["stats_engine", "hypothesis_tester"],
                ["bayesian_analyzer", "ml_toolkit"]
            ),
            AgentCapability(
                "meta_analysis",
                "Perform meta-analyses",
                ["effect_size_calculator", "heterogeneity_tester"],
                ["subgroup_analyzer", "sensitivity_analyzer"]
            ),
            AgentCapability(
                "visualization",
                "Create plots and figures",
                ["plot_generator", "chart_builder"],
                ["interactive_viz", "3d_plotter"]
            )
        ]
    ),
    
    AgentType.WRITING: AgentConfig(
        name="Academic Writing Agent",
        type=AgentType.WRITING,
        description="Drafts and structures academic papers",
        capabilities=[
            AgentCapability(
                "drafting",
                "Generate paper drafts",
                ["text_generator", "structure_template"],
                ["style_adapter", "tone_analyzer"]
            ),
            AgentCapability(
                "formatting",
                "Format according to journal guidelines",
                ["format_engine", "template_matcher"],
                ["latex_converter", "word_formatter"]
            ),
            AgentCapability(
                "abstract_writing",
                "Create structured abstracts",
                ["abstract_generator", "keyword_optimizer"],
                ["highlight_extractor"]
            )
        ]
    ),
    
    AgentType.CITATION: AgentConfig(
        name="Citation & Reference Agent",
        type=AgentType.CITATION,
        description="Manages citations and bibliographies",
        capabilities=[
            AgentCapability(
                "citation_formatting",
                "Format citations in various styles",
                ["citation_formatter", "style_database"],
                ["custom_style_creator"]
            ),
            AgentCapability(
                "reference_management",
                "Manage and organize references",
                ["reference_database", "deduplicator"],
                ["metadata_enricher", "doi_resolver"]
            ),
            AgentCapability(
                "plagiarism_check",
                "Detect potential plagiarism",
                ["text_comparator", "similarity_scorer"],
                ["paraphrase_detector"]
            )
        ]
    ),
    
    AgentType.EDITING: AgentConfig(
        name="Review & Editing Agent",
        type=AgentType.EDITING,
        description="Reviews and improves academic writing",
        capabilities=[
            AgentCapability(
                "grammar_style",
                "Check grammar and style",
                ["grammar_checker", "style_guide"],
                ["readability_scorer", "jargon_detector"]
            ),
            AgentCapability(
                "consistency_check",
                "Ensure consistency throughout",
                ["term_tracker", "abbreviation_checker"],
                ["figure_reference_checker"]
            ),
            AgentCapability(
                "clarity_improvement",
                "Improve clarity and flow",
                ["sentence_simplifier", "transition_suggester"],
                ["paragraph_reorganizer"]
            )
        ]
    ),
    
    AgentType.RESEARCH_DESIGN: AgentConfig(
        name="Research Design Agent",
        type=AgentType.RESEARCH_DESIGN,
        description="Assists with research design and methodology",
        capabilities=[
            AgentCapability(
                "hypothesis_formulation",
                "Formulate research questions and hypotheses",
                ["hypothesis_generator", "question_refiner"],
                ["theory_mapper"]
            ),
            AgentCapability(
                "study_design",
                "Design research studies",
                ["design_selector", "protocol_generator"],
                ["randomization_planner", "blinding_advisor"]
            ),
            AgentCapability(
                "sample_planning",
                "Plan sample size and power",
                ["power_calculator", "sample_size_estimator"],
                ["recruitment_planner"]
            )
        ]
    ),
    
    AgentType.COORDINATOR: AgentConfig(
        name="Coordinator Agent",
        type=AgentType.COORDINATOR,
        description="Orchestrates multi-agent workflows",
        capabilities=[
            AgentCapability(
                "workflow_management",
                "Manage agent workflows",
                ["task_scheduler", "dependency_resolver"],
                ["parallel_executor", "pipeline_manager"]
            ),
            AgentCapability(
                "quality_control",
                "Ensure output quality",
                ["validator", "consistency_checker"],
                ["completeness_verifier"]
            ),
            AgentCapability(
                "progress_tracking",
                "Track and report progress",
                ["progress_monitor", "milestone_tracker"],
                ["report_generator", "dashboard_updater"]
            )
        ]
    )
}

# Workflow Templates
WORKFLOW_TEMPLATES = {
    WorkflowType.SYSTEMATIC_REVIEW: [
        WorkflowStage("protocol_development", AgentType.RESEARCH_DESIGN, 
                     ["research_question"], ["search_protocol", "inclusion_criteria"]),
        WorkflowStage("literature_search", AgentType.LITERATURE,
                     ["search_protocol"], ["paper_collection", "search_report"]),
        WorkflowStage("screening", AgentType.APPRAISAL,
                     ["paper_collection", "inclusion_criteria"], ["included_studies"]),
        WorkflowStage("data_extraction", AgentType.DATA_ANALYSIS,
                     ["included_studies"], ["extracted_data", "study_characteristics"]),
        WorkflowStage("quality_assessment", AgentType.APPRAISAL,
                     ["included_studies"], ["quality_scores", "bias_assessment"]),
        WorkflowStage("synthesis", AgentType.DATA_ANALYSIS,
                     ["extracted_data", "quality_scores"], ["synthesis_results", "figures"]),
        WorkflowStage("writing", AgentType.WRITING,
                     ["synthesis_results"], ["draft_manuscript"]),
        WorkflowStage("citations", AgentType.CITATION,
                     ["draft_manuscript", "included_studies"], ["formatted_manuscript"]),
        WorkflowStage("editing", AgentType.EDITING,
                     ["formatted_manuscript"], ["final_manuscript"])
    ],
    
    WorkflowType.META_ANALYSIS: [
        WorkflowStage("protocol", AgentType.RESEARCH_DESIGN,
                     ["research_question"], ["analysis_plan", "search_strategy"]),
        WorkflowStage("search", AgentType.LITERATURE,
                     ["search_strategy"], ["study_pool"]),
        WorkflowStage("selection", AgentType.APPRAISAL,
                     ["study_pool"], ["eligible_studies"]),
        WorkflowStage("extraction", AgentType.DATA_ANALYSIS,
                     ["eligible_studies"], ["effect_sizes", "study_data"]),
        WorkflowStage("analysis", AgentType.DATA_ANALYSIS,
                     ["effect_sizes"], ["pooled_results", "forest_plots", "heterogeneity"]),
        WorkflowStage("writing", AgentType.WRITING,
                     ["pooled_results"], ["draft"]),
        WorkflowStage("references", AgentType.CITATION,
                     ["draft", "eligible_studies"], ["cited_draft"]),
        WorkflowStage("review", AgentType.EDITING,
                     ["cited_draft"], ["final_paper"])
    ]
}

# Default configuration
DEFAULT_CONFIG = {
    "max_retries": 3,
    "timeout_seconds": 3600,
    "parallel_tasks": 5,
    "cache_enabled": True,
    "cache_ttl_hours": 24,
    "output_format": "docx",
    "language": "en",
    "log_level": "INFO"
}

# Get configuration from environment
def get_env_config() -> Dict[str, Any]:
    """Load configuration from environment variables"""
    config = DEFAULT_CONFIG.copy()
    
    # Override with environment variables if present
    env_mappings = {
        "ACADEMIC_AGENTS_MAX_RETRIES": ("max_retries", int),
        "ACADEMIC_AGENTS_TIMEOUT": ("timeout_seconds", int),
        "ACADEMIC_AGENTS_PARALLEL_TASKS": ("parallel_tasks", int),
        "ACADEMIC_AGENTS_CACHE_ENABLED": ("cache_enabled", lambda x: x.lower() == "true"),
        "ACADEMIC_AGENTS_OUTPUT_FORMAT": ("output_format", str),
        "ACADEMIC_AGENTS_LOG_LEVEL": ("log_level", str)
    }
    
    for env_var, (config_key, converter) in env_mappings.items():
        value = os.getenv(env_var)
        if value:
            try:
                config[config_key] = converter(value)
            except ValueError:
                pass  # Keep default if conversion fails
                
    return config