"""
Setup configuration for Academic Research Agents
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="academic-research-agents",
    version="1.0.0",
    author="Academic Research AI",
    author_email="research@academic-ai.com",
    description="A comprehensive system of AI agents for academic research and paper writing",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/academic-research-agents",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "aiohttp>=3.8.0",
        "asyncio>=3.4.3",
        "pandas>=1.5.0",
        "numpy>=1.23.0",
        "scipy>=1.9.0",
        "matplotlib>=3.5.0",
        "seaborn>=0.12.0",
        "nltk>=3.8",
        "spacy>=3.4.0",
        "transformers>=4.25.0",
        "torch>=1.13.0",
        "scikit-learn>=1.1.0",
        "beautifulsoup4>=4.11.0",
        "pymupdf>=1.21.0",
        "bibtexparser>=1.4.0",
        "requests>=2.28.0",
        "pydantic>=1.10.0",
        "python-docx>=0.8.11",
        "openpyxl>=3.0.10",
        "plotly>=5.11.0",
        "streamlit>=1.15.0",
        "langchain>=0.0.150",
        "openai>=0.27.0",
        "anthropic>=0.3.0",
        "arxiv>=1.4.7",
        "scholarly>=1.7.0",
        "pypdf>=3.0.0",
        "textstat>=0.7.3",
        "language-tool-python>=2.7.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.2.0",
            "pytest-asyncio>=0.20.0",
            "pytest-cov>=4.0.0",
            "black>=22.10.0",
            "flake8>=5.0.0",
            "mypy>=0.990",
            "pre-commit>=2.20.0",
        ],
        "mcp": [
            "mcp>=0.1.0",
            "fastapi>=0.95.0",
            "uvicorn>=0.20.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "academic-agents=academic_research_agents.cli:main",
            "academic-agents-mcp=academic_research_agents.mcp_server:main",
        ],
    },
    include_package_data=True,
    package_data={
        "academic_research_agents": [
            "templates/*.json",
            "prompts/*.txt",
            "resources/*.yaml",
        ],
    },
)