"""
Literature Discovery & Review Agent

Handles searching, retrieving, and synthesizing academic literature.
"""

import asyncio
from typing import Dict, Any, List, Optional, Set
from datetime import datetime
import json
import re
from pathlib import Path

from ..base_agent import BaseAgent, AgentResult, MessageType
from ..config import AgentType, AGENT_CONFIGS
from ..tools.literature_tools import (
    PubMedSearcher, ArxivSearcher, SemanticScholarSearcher,
    PDFParser, PaperSummarizer, CitationNetworkAnalyzer
)
try:
    from ..tools.scholarai_integration import ScholarAISearcher
    SCHOLARAI_AVAILABLE = True
except ImportError:
    SCHOLARAI_AVAILABLE = False

class LiteratureAgent(BaseAgent):
    """Agent for literature discovery and review tasks"""
    
    def __init__(self, agent_id: str = "literature-agent", config: Optional[Dict[str, Any]] = None):
        super().__init__(agent_id, config)
        self.agent_config = AGENT_CONFIGS[AgentType.LITERATURE]
        
        # Initialize tools
        self.searchers = {
            "pubmed": PubMedSearcher(),
            "arxiv": ArxivSearcher(),
            "semantic_scholar": SemanticScholarSearcher()
        }
        
        # Add ScholarAI if available
        if SCHOLARAI_AVAILABLE:
            try:
                self.searchers["scholarai"] = ScholarAISearcher()
                self.logger.info("ScholarAI integration enabled")
            except Exception as e:
                self.logger.warning(f"ScholarAI initialization failed: {e}")
        self.pdf_parser = PDFParser()
        self.summarizer = PaperSummarizer()
        self.citation_analyzer = CitationNetworkAnalyzer()
        
        # Search cache
        self.search_cache: Dict[str, List[Dict]] = {}
        self.parsed_papers: Dict[str, Dict] = {}
        
    async def _setup_resources(self) -> None:
        """Initialize agent-specific resources"""
        # Initialize NLP models for summarization
        await self.summarizer.initialize()
        self.logger.info("Literature agent resources initialized")
        
    async def _cleanup_resources(self) -> None:
        """Cleanup agent-specific resources"""
        await self.summarizer.cleanup()
        self.search_cache.clear()
        self.parsed_papers.clear()
        
    def get_capabilities(self) -> List[str]:
        """Return list of agent capabilities"""
        return [cap.name for cap in self.agent_config.capabilities]
    
    async def process(self, task: Dict[str, Any]) -> AgentResult:
        """Process literature-related tasks"""
        start_time = datetime.now()
        task_type = task.get("type", "")
        
        try:
            if task_type == "search":
                result = await self._search_literature(task)
            elif task_type == "parse_pdf":
                result = await self._parse_pdf(task)
            elif task_type == "summarize":
                result = await self._summarize_papers(task)
            elif task_type == "analyze_citations":
                result = await self._analyze_citations(task)
            elif task_type == "systematic_search":
                result = await self._systematic_search(task)
            elif task_type == "find_similar":
                result = await self._find_similar_papers(task)
            else:
                return self.create_result(
                    False, 
                    errors=[f"Unknown task type: {task_type}"]
                )
            
            return self.create_result(
                True,
                data=result,
                start_time=start_time
            )
            
        except Exception as e:
            self.logger.error(f"Error processing task: {str(e)}")
            return self.create_result(
                False,
                errors=[str(e)],
                start_time=start_time
            )
    
    async def _search_literature(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Search for academic literature"""
        query = task.get("query", "")
        databases = task.get("databases", ["pubmed", "arxiv", "semantic_scholar"])
        max_results = task.get("max_results", 50)
        filters = task.get("filters", {})
        
        # Check cache
        cache_key = f"{query}_{json.dumps(databases)}_{max_results}"
        if cache_key in self.search_cache:
            self.logger.info(f"Returning cached results for query: {query}")
            return {"papers": self.search_cache[cache_key], "from_cache": True}
        
        # Parallel search across databases
        search_tasks = []
        for db in databases:
            if db in self.searchers:
                search_tasks.append(
                    self._search_database(db, query, max_results, filters)
                )
        
        results = await asyncio.gather(*search_tasks, return_exceptions=True)
        
        # Combine and deduplicate results
        all_papers = []
        seen_titles = set()
        
        for db_results in results:
            if isinstance(db_results, Exception):
                self.logger.error(f"Search error: {db_results}")
                continue
                
            for paper in db_results:
                # Simple deduplication by title
                title_key = self._normalize_title(paper.get("title", ""))
                if title_key not in seen_titles:
                    seen_titles.add(title_key)
                    all_papers.append(paper)
        
        # Sort by relevance/date
        all_papers.sort(key=lambda x: x.get("relevance_score", 0), reverse=True)
        
        # Cache results
        self.search_cache[cache_key] = all_papers[:max_results]
        
        return {
            "papers": all_papers[:max_results],
            "total_found": len(all_papers),
            "databases_searched": databases,
            "query": query
        }
    
    async def _search_database(self, database: str, query: str, 
                              max_results: int, filters: Dict) -> List[Dict]:
        """Search a specific database"""
        searcher = self.searchers[database]
        try:
            results = await searcher.search(query, max_results, filters)
            # Add source database to each result
            for paper in results:
                paper["source_database"] = database
            return results
        except Exception as e:
            self.logger.error(f"Error searching {database}: {e}")
            return []
    
    async def _parse_pdf(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Parse PDF document"""
        pdf_path = task.get("pdf_path")
        pdf_url = task.get("pdf_url")
        extract_figures = task.get("extract_figures", False)
        extract_tables = task.get("extract_tables", True)
        
        if not pdf_path and not pdf_url:
            raise ValueError("Either pdf_path or pdf_url must be provided")
        
        # Check if already parsed
        cache_key = pdf_path or pdf_url
        if cache_key in self.parsed_papers:
            return self.parsed_papers[cache_key]
        
        # Parse PDF
        parsed_content = await self.pdf_parser.parse(
            pdf_path=pdf_path,
            pdf_url=pdf_url,
            extract_figures=extract_figures,
            extract_tables=extract_tables
        )
        
        # Extract structured information
        structured_info = self._extract_structured_info(parsed_content)
        
        # Cache parsed content
        self.parsed_papers[cache_key] = structured_info
        
        return structured_info
    
    async def _summarize_papers(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Summarize one or more papers"""
        papers = task.get("papers", [])
        summary_type = task.get("summary_type", "abstract")  # abstract, detailed, comparative
        max_length = task.get("max_length", 500)
        
        summaries = []
        
        for paper in papers:
            if isinstance(paper, str):
                # It's a PDF path/URL, parse first
                parsed = await self._parse_pdf({"pdf_path": paper})
                paper_content = parsed
            else:
                paper_content = paper
            
            summary = await self.summarizer.summarize(
                paper_content,
                summary_type=summary_type,
                max_length=max_length
            )
            
            summaries.append({
                "title": paper_content.get("title", "Unknown"),
                "summary": summary,
                "key_findings": self._extract_key_findings(paper_content),
                "methodology": self._extract_methodology(paper_content),
                "limitations": self._extract_limitations(paper_content)
            })
        
        # If multiple papers, create comparative summary
        if len(summaries) > 1 and summary_type == "comparative":
            comparative = await self._create_comparative_summary(summaries)
            return {
                "individual_summaries": summaries,
                "comparative_summary": comparative
            }
        
        return {"summaries": summaries}
    
    async def _analyze_citations(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze citation networks"""
        papers = task.get("papers", [])
        analysis_type = task.get("analysis_type", "network")  # network, influence, gaps
        depth = task.get("depth", 1)  # How many citation levels to explore
        
        # Build citation network
        citation_data = await self.citation_analyzer.build_network(papers, depth)
        
        analysis_results = {
            "network_stats": self._calculate_network_stats(citation_data),
            "influential_papers": self._identify_influential_papers(citation_data),
            "citation_clusters": self._identify_clusters(citation_data),
            "temporal_trends": self._analyze_temporal_trends(citation_data)
        }
        
        if analysis_type == "gaps":
            analysis_results["research_gaps"] = self._identify_research_gaps(citation_data)
        
        return analysis_results
    
    async def _systematic_search(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Perform systematic literature search with PRISMA compliance"""
        protocol = task.get("protocol", {})
        search_strings = protocol.get("search_strings", [])
        inclusion_criteria = protocol.get("inclusion_criteria", [])
        exclusion_criteria = protocol.get("exclusion_criteria", [])
        
        # Phase 1: Initial search
        all_results = []
        search_log = []
        
        for search_string in search_strings:
            search_result = await self._search_literature({
                "query": search_string,
                "databases": protocol.get("databases", ["pubmed", "arxiv"]),
                "max_results": 1000
            })
            
            all_results.extend(search_result["papers"])
            search_log.append({
                "search_string": search_string,
                "results_count": len(search_result["papers"]),
                "timestamp": datetime.now().isoformat()
            })
        
        # Phase 2: Deduplication
        unique_papers = self._deduplicate_papers(all_results)
        
        # Phase 3: Title/Abstract screening
        screened_papers = self._screen_papers(
            unique_papers,
            inclusion_criteria,
            exclusion_criteria
        )
        
        # Generate PRISMA flow diagram data
        prisma_data = {
            "identification": {
                "records_identified": len(all_results),
                "databases": search_log
            },
            "screening": {
                "records_after_duplicates": len(unique_papers),
                "records_screened": len(unique_papers),
                "records_excluded": len(unique_papers) - len(screened_papers)
            },
            "included": {
                "studies_included": len(screened_papers)
            }
        }
        
        return {
            "included_studies": screened_papers,
            "prisma_flow": prisma_data,
            "search_log": search_log,
            "protocol": protocol
        }
    
    async def _find_similar_papers(self, task: Dict[str, Any]) -> Dict[str, Any]:
        """Find papers similar to a given paper"""
        reference_paper = task.get("reference_paper")
        similarity_threshold = task.get("similarity_threshold", 0.7)
        max_similar = task.get("max_similar", 20)
        
        # Extract features from reference paper
        if isinstance(reference_paper, str):
            reference_paper = await self._parse_pdf({"pdf_path": reference_paper})
        
        # Find similar papers using multiple methods
        similar_by_citations = await self._find_similar_by_citations(reference_paper)
        similar_by_content = await self._find_similar_by_content(reference_paper)
        similar_by_authors = await self._find_similar_by_authors(reference_paper)
        
        # Combine and rank results
        all_similar = self._combine_similarity_results(
            similar_by_citations,
            similar_by_content,
            similar_by_authors,
            similarity_threshold
        )
        
        return {
            "similar_papers": all_similar[:max_similar],
            "reference_paper": reference_paper.get("title", "Unknown"),
            "similarity_methods": ["citations", "content", "authors"]
        }
    
    def _normalize_title(self, title: str) -> str:
        """Normalize title for deduplication"""
        # Remove special characters and convert to lowercase
        normalized = re.sub(r'[^a-zA-Z0-9\s]', '', title.lower())
        # Remove extra spaces
        normalized = ' '.join(normalized.split())
        return normalized
    
    def _extract_structured_info(self, parsed_content: Dict) -> Dict[str, Any]:
        """Extract structured information from parsed content"""
        text = parsed_content.get("text", "")
        
        return {
            "title": self._extract_title(parsed_content),
            "authors": self._extract_authors(parsed_content),
            "abstract": self._extract_abstract(text),
            "keywords": self._extract_keywords(text),
            "sections": self._extract_sections(text),
            "references": self._extract_references(text),
            "figures": parsed_content.get("figures", []),
            "tables": parsed_content.get("tables", []),
            "metadata": parsed_content.get("metadata", {})
        }
    
    def _extract_title(self, parsed_content: Dict) -> str:
        """Extract paper title"""
        # Try metadata first
        if "metadata" in parsed_content and "title" in parsed_content["metadata"]:
            return parsed_content["metadata"]["title"]
        
        # Try to extract from text
        text = parsed_content.get("text", "")
        lines = text.split('\n')
        for i, line in enumerate(lines[:10]):  # Check first 10 lines
            if len(line) > 10 and len(line) < 200:
                return line.strip()
        
        return "Unknown Title"
    
    def _extract_authors(self, parsed_content: Dict) -> List[str]:
        """Extract author names"""
        # Implementation would extract authors from metadata or text
        return parsed_content.get("metadata", {}).get("authors", [])
    
    def _extract_abstract(self, text: str) -> str:
        """Extract abstract from paper text"""
        # Look for abstract section
        abstract_pattern = r'(?i)abstract[:\s]*(.*?)(?=\n\s*\n|\n\s*introduction|\n\s*1\.)'
        match = re.search(abstract_pattern, text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return ""
    
    def _extract_keywords(self, text: str) -> List[str]:
        """Extract keywords from paper"""
        # Look for keywords section
        keywords_pattern = r'(?i)keywords?[:\s]*(.*?)(?=\n\s*\n|\n\s*[A-Z])'
        match = re.search(keywords_pattern, text)
        if match:
            keywords_text = match.group(1)
            # Split by common delimiters
            keywords = re.split(r'[;,\n]', keywords_text)
            return [k.strip() for k in keywords if k.strip()]
        return []
    
    def _extract_sections(self, text: str) -> Dict[str, str]:
        """Extract paper sections"""
        sections = {}
        
        # Common section patterns
        section_pattern = r'\n\s*(\d+\.?\s*[A-Z][^.\n]*)\n'
        matches = re.finditer(section_pattern, text)
        
        section_starts = []
        for match in matches:
            section_starts.append((match.start(), match.group(1).strip()))
        
        # Extract section content
        for i, (start, title) in enumerate(section_starts):
            end = section_starts[i+1][0] if i+1 < len(section_starts) else len(text)
            content = text[start:end].strip()
            sections[title] = content
        
        return sections
    
    def _extract_references(self, text: str) -> List[str]:
        """Extract references from paper"""
        # Look for references section
        ref_pattern = r'(?i)references?\s*\n(.*?)(?=\n\s*appendix|\Z)'
        match = re.search(ref_pattern, text, re.DOTALL)
        
        if match:
            ref_text = match.group(1)
            # Split by reference numbers or bullets
            refs = re.split(r'\n\s*\[\d+\]|\n\s*\d+\.|\n\s*•', ref_text)
            return [r.strip() for r in refs if r.strip()]
        
        return []
    
    def _extract_key_findings(self, paper: Dict) -> List[str]:
        """Extract key findings from paper"""
        # This would use NLP to extract key findings
        # Placeholder implementation
        return []
    
    def _extract_methodology(self, paper: Dict) -> Dict[str, Any]:
        """Extract methodology information"""
        # This would extract study design, methods, etc.
        # Placeholder implementation
        return {}
    
    def _extract_limitations(self, paper: Dict) -> List[str]:
        """Extract study limitations"""
        # This would extract limitations from discussion/conclusion
        # Placeholder implementation
        return []
    
    async def _create_comparative_summary(self, summaries: List[Dict]) -> Dict[str, Any]:
        """Create comparative summary of multiple papers"""
        # This would compare and contrast multiple papers
        # Placeholder implementation
        return {
            "common_themes": [],
            "contrasting_findings": [],
            "methodological_differences": [],
            "consensus_points": []
        }
    
    def _calculate_network_stats(self, citation_data: Dict) -> Dict[str, Any]:
        """Calculate citation network statistics"""
        # Placeholder implementation
        return {
            "total_papers": len(citation_data),
            "total_citations": 0,
            "average_citations": 0,
            "network_density": 0
        }
    
    def _identify_influential_papers(self, citation_data: Dict) -> List[Dict]:
        """Identify most influential papers in network"""
        # Placeholder implementation
        return []
    
    def _identify_clusters(self, citation_data: Dict) -> List[Dict]:
        """Identify citation clusters"""
        # Placeholder implementation
        return []
    
    def _analyze_temporal_trends(self, citation_data: Dict) -> Dict[str, Any]:
        """Analyze temporal trends in citations"""
        # Placeholder implementation
        return {
            "citations_by_year": {},
            "emerging_topics": [],
            "declining_topics": []
        }
    
    def _identify_research_gaps(self, citation_data: Dict) -> List[str]:
        """Identify potential research gaps"""
        # Placeholder implementation
        return []
    
    def _deduplicate_papers(self, papers: List[Dict]) -> List[Dict]:
        """Deduplicate papers based on multiple criteria"""
        seen = set()
        unique = []
        
        for paper in papers:
            # Create unique key based on title and authors
            key = (
                self._normalize_title(paper.get("title", "")),
                tuple(sorted(paper.get("authors", [])))
            )
            
            if key not in seen:
                seen.add(key)
                unique.append(paper)
        
        return unique
    
    def _screen_papers(self, papers: List[Dict], 
                      inclusion: List[str], exclusion: List[str]) -> List[Dict]:
        """Screen papers based on inclusion/exclusion criteria"""
        screened = []
        
        for paper in papers:
            # Check inclusion criteria
            if self._meets_criteria(paper, inclusion, must_meet_all=True):
                # Check exclusion criteria
                if not self._meets_criteria(paper, exclusion, must_meet_all=False):
                    screened.append(paper)
        
        return screened
    
    def _meets_criteria(self, paper: Dict, criteria: List[str], 
                       must_meet_all: bool) -> bool:
        """Check if paper meets given criteria"""
        # Placeholder implementation
        # Would implement actual criteria checking logic
        return True
    
    async def _find_similar_by_citations(self, paper: Dict) -> List[Dict]:
        """Find similar papers based on citation overlap"""
        # Placeholder implementation
        return []
    
    async def _find_similar_by_content(self, paper: Dict) -> List[Dict]:
        """Find similar papers based on content similarity"""
        # Placeholder implementation
        return []
    
    async def _find_similar_by_authors(self, paper: Dict) -> List[Dict]:
        """Find similar papers by same authors"""
        # Placeholder implementation
        return []
    
    def _combine_similarity_results(self, *results: List[Dict], 
                                   threshold: float) -> List[Dict]:
        """Combine similarity results from different methods"""
        # Placeholder implementation
        return []