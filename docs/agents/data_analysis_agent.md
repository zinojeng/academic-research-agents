# Data Analysis Agent

## Overview

The Data Analysis Agent specializes in statistical analysis, data visualization, and quantitative research methods. It supports everything from basic descriptive statistics to complex meta-analyses, helping researchers analyze data accurately and present results effectively.

## Core Capabilities

### 1. Statistical Analysis
- Descriptive statistics (mean, median, SD, IQR)
- Inferential statistics (t-tests, ANOVA, regression)
- Non-parametric tests (Mann-Whitney, Kruskal-Wallis)
- Correlation and association analysis
- Survival analysis (Kaplan-Meier, Cox regression)
- Bayesian statistics

### 2. Meta-Analysis
- Effect size calculation (OR, RR, SMD, MD)
- Fixed and random effects models
- Heterogeneity assessment (I², Q statistic)
- Subgroup analysis
- Meta-regression
- Sensitivity analysis
- Publication bias assessment

### 3. Data Visualization
- Forest plots for meta-analysis
- Scatter plots and regression lines
- Box plots and violin plots
- Kaplan-Meier survival curves
- Heatmaps and correlation matrices
- Interactive dashboards

### 4. Power Analysis
- Sample size calculation
- Power estimation
- Effect size determination
- Optimal allocation ratios
- Cluster randomization adjustments

### 5. Machine Learning
- Predictive modeling
- Classification algorithms
- Clustering analysis
- Feature selection
- Model validation

## Functions

### `analyze`
Perform statistical analysis on research data.

**Parameters:**
- `data` (object/string, required): Data object or file path
- `analysis_type` (string): Type of analysis ["descriptive", "inferential", "regression", "survival"]
- `variables` (object): Variable specifications
- `confidence_level` (float): Confidence level (default: 0.95)

**Example:**
```python
{
    "type": "analyze",
    "data": "path/to/data.csv",
    "analysis_type": "regression",
    "variables": {
        "dependent": "outcome",
        "independent": ["age", "treatment", "gender"],
        "covariates": ["bmi", "smoking"]
    },
    "confidence_level": 0.95
}
```

### `meta_analysis`
Conduct meta-analysis of multiple studies.

**Parameters:**
- `studies` (array, required): Studies with effect sizes
- `effect_measure` (string): Type of effect ["OR", "RR", "MD", "SMD"]
- `model` (string): Analysis model ["fixed", "random"]
- `subgroups` (array): Subgroup variables

**Example:**
```python
{
    "type": "meta_analysis",
    "studies": [
        {
            "study_id": "Smith2023",
            "effect_size": 0.75,
            "ci_lower": 0.60,
            "ci_upper": 0.93,
            "n_treatment": 150,
            "n_control": 148
        }
    ],
    "effect_measure": "RR",
    "model": "random",
    "subgroups": ["study_quality", "region"]
}
```

### `visualize`
Create data visualizations.

**Parameters:**
- `data` (object, required): Data to visualize
- `plot_type` (string): Type of plot ["forest", "scatter", "box", "survival"]
- `options` (object): Visualization options
- `format` (string): Output format ["png", "svg", "html"]

**Example:**
```python
{
    "type": "visualize",
    "data": analysis_results,
    "plot_type": "forest",
    "options": {
        "title": "Treatment Effect on Mortality",
        "show_weights": true,
        "show_prediction_interval": true
    },
    "format": "png"
}
```

### `power_analysis`
Calculate statistical power or sample size.

**Parameters:**
- `calculation_type` (string): What to calculate ["sample_size", "power", "effect_size"]
- `test_type` (string): Statistical test type
- `parameters` (object): Test-specific parameters
- `alpha` (float): Significance level (default: 0.05)

**Example:**
```python
{
    "type": "power_analysis",
    "calculation_type": "sample_size",
    "test_type": "two_sample_t_test",
    "parameters": {
        "effect_size": 0.5,
        "power": 0.8,
        "allocation_ratio": 1
    },
    "alpha": 0.05
}
```

### `extract_data`
Extract data from studies for meta-analysis.

**Parameters:**
- `papers` (array, required): Papers with results sections
- `outcomes` (array): Outcomes to extract
- `time_points` (array): Time points of interest

**Example:**
```python
{
    "type": "extract_data",
    "papers": [paper1, paper2],
    "outcomes": ["mortality", "adverse_events"],
    "time_points": ["30_days", "1_year"]
}
```

## Usage Examples

### Basic Statistical Analysis
```
User: "Analyze this clinical trial data"

Agent Action:
1. Loads and validates data
2. Checks data distribution
3. Performs appropriate tests
4. Calculates effect sizes
5. Generates confidence intervals
6. Creates visualization
7. Interprets results
```

### Meta-Analysis Workflow
```
User: "Conduct a meta-analysis of these 10 RCTs"

Agent Action:
1. Extracts effect sizes from each study
2. Assesses heterogeneity
3. Chooses appropriate model
4. Calculates pooled effect
5. Performs sensitivity analysis
6. Creates forest plot
7. Tests for publication bias
8. Generates summary report
```

### Power Calculation
```
User: "How many participants do I need for 80% power?"

Agent Action:
1. Clarifies study design
2. Determines effect size
3. Sets alpha level
4. Accounts for dropouts
5. Considers clustering
6. Calculates sample size
7. Provides allocation details
```

## Best Practices

### For Statistical Analysis
1. **Check assumptions**: Normality, homogeneity, independence
2. **Handle missing data**: Document approach (complete case, imputation)
3. **Adjust for multiple testing**: Bonferroni, FDR correction
4. **Report effect sizes**: Not just p-values
5. **Include confidence intervals**: Precision matters

### For Meta-Analysis
1. **Pre-specify protocol**: Analysis plan before seeing data
2. **Assess heterogeneity**: Don't ignore variation
3. **Explore sources**: Subgroup and sensitivity analyses
4. **Check publication bias**: Funnel plots, Egger's test
5. **Use PRISMA**: Follow reporting guidelines

### For Visualization
1. **Choose appropriate plots**: Match visualization to data type
2. **Avoid chartjunk**: Clean, professional graphics
3. **Include uncertainties**: Error bars, confidence bands
4. **Use color wisely**: Consider colorblind-friendly palettes
5. **Label clearly**: Axes, units, legends

### For Power Analysis
1. **Use realistic effects**: Based on literature or pilot data
2. **Consider dropouts**: Inflate sample size accordingly
3. **Account for clustering**: If applicable
4. **Document assumptions**: All parameter choices
5. **Perform sensitivity**: Various effect sizes

## Statistical Methods

### Parametric Tests
- **t-tests**: One-sample, two-sample, paired
- **ANOVA**: One-way, two-way, repeated measures
- **Linear regression**: Simple, multiple, hierarchical
- **Logistic regression**: Binary, ordinal, multinomial

### Non-Parametric Tests
- **Mann-Whitney U**: Two independent samples
- **Wilcoxon signed-rank**: Paired samples
- **Kruskal-Wallis**: Multiple groups
- **Spearman correlation**: Rank correlation

### Meta-Analysis Models
- **Fixed effect**: Assumes one true effect
- **Random effects**: Allows effect variation
- **Mixed effects**: Includes moderators

## Output Formats

### Statistical Analysis Result
```json
{
    "test": "independent_t_test",
    "groups": {
        "treatment": {
            "n": 75,
            "mean": 45.2,
            "sd": 12.3
        },
        "control": {
            "n": 73,
            "mean": 52.1,
            "sd": 11.8
        }
    },
    "results": {
        "t_statistic": -3.24,
        "df": 146,
        "p_value": 0.0015,
        "effect_size": {
            "cohens_d": -0.57,
            "ci_95": [-0.91, -0.23]
        },
        "mean_difference": -6.9,
        "ci_95": [-11.1, -2.7]
    }
}
```

### Meta-Analysis Result
```json
{
    "pooled_effect": {
        "estimate": 0.72,
        "ci_lower": 0.61,
        "ci_upper": 0.85,
        "p_value": 0.0001
    },
    "heterogeneity": {
        "Q": 15.3,
        "df": 9,
        "p_value": 0.083,
        "I_squared": 41.2,
        "tau_squared": 0.048
    },
    "studies_included": 10,
    "total_participants": 4523,
    "model": "random_effects",
    "forest_plot": "path/to/forest_plot.png"
}
```

### Power Analysis Result
```json
{
    "calculation": "sample_size",
    "test": "two_sample_t_test",
    "parameters": {
        "effect_size": 0.5,
        "alpha": 0.05,
        "power": 0.8,
        "allocation_ratio": 1
    },
    "results": {
        "n_per_group": 64,
        "total_n": 128,
        "actual_power": 0.801,
        "critical_value": 1.98
    }
}
```

## Integration with Other Agents

### Literature Agent Integration
- Receive extracted data from papers
- Request additional studies for analysis
- Get quality scores for weighting

### Appraisal Agent Integration
- Use quality assessments in sensitivity analysis
- Weight studies by quality scores
- Exclude high-bias studies

### Writing Agent Integration
- Generate results sections
- Create statistical methods descriptions
- Format tables and figures

## Common Issues and Solutions

### Data Format Problems
- **Issue**: Incompatible data formats
- **Solution**: Automatic format detection and conversion

### Missing Data
- **Issue**: Incomplete datasets
- **Solution**: Multiple imputation options, sensitivity analysis

### Heterogeneity
- **Issue**: High I² in meta-analysis
- **Solution**: Explore with subgroups, consider not pooling

### Assumption Violations
- **Issue**: Non-normal data
- **Solution**: Suggest transformations or non-parametric tests

## Advanced Features

### Bayesian Analysis
- Prior specification
- MCMC sampling
- Posterior distributions
- Bayes factors

### Network Meta-Analysis
- Multiple treatment comparisons
- Direct and indirect evidence
- Ranking probabilities

### Machine Learning
- Cross-validation
- Feature importance
- Model selection
- Prediction intervals

### Simulation
- Monte Carlo methods
- Bootstrap confidence intervals
- Permutation tests

### Real-Time Analysis
- Live data connections
- Automated reporting
- Dashboard generation