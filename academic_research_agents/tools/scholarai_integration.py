"""
ScholarAI Integration for Academic Research Agents

This module provides integration with ScholarAI API for enhanced literature search capabilities.
"""

import os
import asyncio
from typing import Dict, Any, List, Optional
import aiohttp
import json
from datetime import datetime

class ScholarAIClient:
    """Client for interacting with ScholarAI API"""
    
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("SCHOLARAI_API_KEY")
        if not self.api_key:
            raise ValueError("ScholarAI API key not provided")
        
        self.base_url = "https://api.scholarai.io/v1"
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        self.session = None
    
    async def __aenter__(self):
        self.session = aiohttp.ClientSession(headers=self.headers)
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        if self.session:
            await self.session.close()
    
    async def search_papers(self, query: str, filters: Optional[Dict] = None, 
                          limit: int = 50) -> List[Dict[str, Any]]:
        """
        Search for academic papers using ScholarAI
        
        Args:
            query: Search query string
            filters: Optional filters (year, author, journal, etc.)
            limit: Maximum number of results
            
        Returns:
            List of paper dictionaries
        """
        endpoint = f"{self.base_url}/search"
        
        params = {
            "q": query,
            "limit": limit
        }
        
        if filters:
            # Apply filters
            if "year_from" in filters:
                params["year_from"] = filters["year_from"]
            if "year_to" in filters:
                params["year_to"] = filters["year_to"]
            if "author" in filters:
                params["author"] = filters["author"]
            if "journal" in filters:
                params["journal"] = filters["journal"]
            if "min_citations" in filters:
                params["min_citations"] = filters["min_citations"]
        
        async with self.session.get(endpoint, params=params) as response:
            if response.status == 200:
                data = await response.json()
                return data.get("papers", [])
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def get_paper_details(self, paper_id: str) -> Dict[str, Any]:
        """
        Get detailed information about a specific paper
        
        Args:
            paper_id: ScholarAI paper ID or DOI
            
        Returns:
            Detailed paper information
        """
        endpoint = f"{self.base_url}/paper/{paper_id}"
        
        async with self.session.get(endpoint) as response:
            if response.status == 200:
                return await response.json()
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def get_citations(self, paper_id: str, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Get citations for a paper
        
        Args:
            paper_id: ScholarAI paper ID or DOI
            limit: Maximum number of citations
            
        Returns:
            List of citing papers
        """
        endpoint = f"{self.base_url}/paper/{paper_id}/citations"
        params = {"limit": limit}
        
        async with self.session.get(endpoint, params=params) as response:
            if response.status == 200:
                data = await response.json()
                return data.get("citations", [])
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def get_references(self, paper_id: str) -> List[Dict[str, Any]]:
        """
        Get references from a paper
        
        Args:
            paper_id: ScholarAI paper ID or DOI
            
        Returns:
            List of referenced papers
        """
        endpoint = f"{self.base_url}/paper/{paper_id}/references"
        
        async with self.session.get(endpoint) as response:
            if response.status == 200:
                data = await response.json()
                return data.get("references", [])
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def get_related_papers(self, paper_id: str, limit: int = 20) -> List[Dict[str, Any]]:
        """
        Get papers related to a given paper
        
        Args:
            paper_id: ScholarAI paper ID or DOI
            limit: Maximum number of related papers
            
        Returns:
            List of related papers
        """
        endpoint = f"{self.base_url}/paper/{paper_id}/related"
        params = {"limit": limit}
        
        async with self.session.get(endpoint, params=params) as response:
            if response.status == 200:
                data = await response.json()
                return data.get("related_papers", [])
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def get_full_text(self, paper_id: str) -> Optional[str]:
        """
        Get full text of a paper if available
        
        Args:
            paper_id: ScholarAI paper ID or DOI
            
        Returns:
            Full text content or None if not available
        """
        endpoint = f"{self.base_url}/paper/{paper_id}/fulltext"
        
        async with self.session.get(endpoint) as response:
            if response.status == 200:
                data = await response.json()
                return data.get("full_text")
            elif response.status == 404:
                return None
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def search_by_author(self, author_name: str, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Search papers by a specific author
        
        Args:
            author_name: Author name to search
            limit: Maximum number of results
            
        Returns:
            List of papers by the author
        """
        endpoint = f"{self.base_url}/author/search"
        params = {
            "name": author_name,
            "limit": limit
        }
        
        async with self.session.get(endpoint, params=params) as response:
            if response.status == 200:
                data = await response.json()
                return data.get("papers", [])
            else:
                error = await response.text()
                raise Exception(f"ScholarAI API error: {response.status} - {error}")
    
    async def batch_search(self, queries: List[str]) -> Dict[str, List[Dict[str, Any]]]:
        """
        Perform multiple searches in parallel
        
        Args:
            queries: List of search queries
            
        Returns:
            Dictionary mapping queries to results
        """
        tasks = []
        for query in queries:
            task = self.search_papers(query)
            tasks.append(task)
        
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        return {
            query: result if not isinstance(result, Exception) else []
            for query, result in zip(queries, results)
        }


class ScholarAISearcher:
    """
    ScholarAI implementation of the base searcher interface
    Compatible with the Literature Agent
    """
    
    def __init__(self, api_key: Optional[str] = None):
        self.client = ScholarAIClient(api_key)
    
    async def search(self, query: str, max_results: int, filters: Dict) -> List[Dict]:
        """
        Search ScholarAI and return results in standard format
        
        Args:
            query: Search query
            max_results: Maximum results to return
            filters: Search filters
            
        Returns:
            List of papers in standard format
        """
        async with self.client as client:
            # Search papers
            papers = await client.search_papers(query, filters, max_results)
            
            # Convert to standard format
            standardized_papers = []
            for paper in papers:
                standardized = self._standardize_paper(paper)
                standardized_papers.append(standardized)
            
            return standardized_papers
    
    def _standardize_paper(self, paper: Dict[str, Any]) -> Dict[str, Any]:
        """
        Convert ScholarAI paper format to standard format
        
        Args:
            paper: ScholarAI paper object
            
        Returns:
            Standardized paper dictionary
        """
        return {
            "title": paper.get("title", ""),
            "authors": paper.get("authors", []),
            "year": paper.get("year"),
            "journal": paper.get("journal", ""),
            "doi": paper.get("doi"),
            "pmid": paper.get("pmid"),
            "abstract": paper.get("abstract", ""),
            "citation_count": paper.get("citation_count", 0),
            "url": paper.get("url"),
            "pdf_url": paper.get("pdf_url"),
            "source_database": "scholarai",
            "scholarai_id": paper.get("id"),
            "keywords": paper.get("keywords", []),
            "relevance_score": paper.get("relevance_score", 0)
        }


class EnhancedLiteratureAgent:
    """
    Extension of Literature Agent with ScholarAI integration
    """
    
    def __init__(self, base_agent, scholarai_api_key: Optional[str] = None):
        self.base_agent = base_agent
        self.scholarai_searcher = ScholarAISearcher(scholarai_api_key)
        
        # Add ScholarAI to available searchers
        if hasattr(base_agent, 'searchers'):
            base_agent.searchers["scholarai"] = self.scholarai_searcher
    
    async def search_with_scholarai_enhancement(self, query: str, 
                                               use_scholarai: bool = True,
                                               **kwargs) -> Dict[str, Any]:
        """
        Enhanced search that includes ScholarAI results
        
        Args:
            query: Search query
            use_scholarai: Whether to include ScholarAI results
            **kwargs: Additional search parameters
            
        Returns:
            Enhanced search results
        """
        # Get base results
        base_results = await self.base_agent.search_literature({
            "query": query,
            **kwargs
        })
        
        if use_scholarai and "scholarai" not in kwargs.get("databases", []):
            # Add ScholarAI results
            scholarai_results = await self.scholarai_searcher.search(
                query,
                kwargs.get("max_results", 50),
                kwargs.get("filters", {})
            )
            
            # Merge results
            all_papers = base_results.get("papers", []) + scholarai_results
            
            # Deduplicate by DOI/title
            seen = set()
            unique_papers = []
            for paper in all_papers:
                key = (paper.get("doi"), paper.get("title"))
                if key not in seen:
                    seen.add(key)
                    unique_papers.append(paper)
            
            base_results["papers"] = unique_papers
            base_results["databases_searched"].append("scholarai")
        
        return base_results


# Example usage
async def example_usage():
    """Example of using ScholarAI integration"""
    
    # Direct API usage
    async with ScholarAIClient() as client:
        # Search for papers
        papers = await client.search_papers(
            "machine learning drug discovery",
            filters={"year_from": 2020},
            limit=10
        )
        
        print(f"Found {len(papers)} papers")
        
        # Get details of first paper
        if papers:
            paper_id = papers[0].get("id")
            details = await client.get_paper_details(paper_id)
            print(f"First paper: {details.get('title')}")
            
            # Get citations
            citations = await client.get_citations(paper_id, limit=5)
            print(f"Has {len(citations)} citations")


if __name__ == "__main__":
    # Run example
    asyncio.run(example_usage())