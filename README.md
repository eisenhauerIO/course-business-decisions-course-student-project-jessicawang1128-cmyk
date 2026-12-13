[![Run Notebook](https://github.com/eisenhauerIO/course-business-decisions-course-student-project-jessicawang1128-cmyk/actions/workflows/run-notebook.yml/badge.svg)](https://github.com/eisenhauerIO/course-business-decisions-course-student-project-jessicawang1128-cmyk/actions/workflows/run-notebook.yml)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

# Causal Inference in Email Marketing: Evaluating Selection Bias and Inverse Probability Weighting

**Author:** Jessica Wang

## Project Overview

This project investigates the causal effects of email marketing on customer behavior and evaluates the effectiveness of inverse probability weighting (IPW) in adjusting for selection bias. Using the Kevin Hillstrom MineThatData E-Mail Analytics dataset (2008), which contains 64,000 customer observations from a randomized experiment, the analysis examines three outcomes: website visits, conversion, and customer spending.

## Methodology

1. Establish experimental benchmarks using the original randomized dataset.
2. Construct a nonrandomized sample through covariate-dependent selection.
3. Evaluate selection bias using naive treatment effect estimates.
4. Apply propensity score-based IPW and assess covariate balance.
5. Conduct 200 Monte Carlo simulations to evaluate estimator performance.

## Key Findings

| Outcome | Experimental | Naive | IPW | Deviation Reduction |
|---|---:|---:|---:|---:|
| Visit | 0.060882 | 0.073089 | 0.060619 | 97.85% |
| Conversion | 0.004955 | 0.006035 | 0.005210 | 76.39% |
| Spending ($) | 0.596796 | 0.669910 | 0.594749 | 97.20% |

- Email marketing positively affects all three outcomes in the randomized experiment.
- IPW reduces mean absolute standardized mean difference by 90.9%.
- Across 200 simulations, IPW consistently produces visit effect estimates closer to the experimental benchmark and reduces RMSD by 80.81%.

![Covariate Balance](files/covariate_balance_before_after_ipw.png)

![Monte Carlo Distribution](files/simulation_treatment_effect_distribution.png)

These findings demonstrate the importance of adjusting for selection bias when evaluating marketing effectiveness, conditional on the specified selection mechanism and identification assumptions.

## Repository Structure

- `project.ipynb`: Complete analysis and results.
- `data/`: Original email marketing dataset.
- `files/`: Exported visualizations.
- `environment.yml`: Project dependencies.
- `tests/`: Dependency tests.

## Reproducibility

Create and activate the Conda environment:

```bash
conda env create -f environment.yml
conda activate projects-student-template
```

Launch JupyterLab:

```bash
jupyter lab
```

Open `project.ipynb` and run all cells.

To verify notebook execution:

```bash
pytest --nbmake project.ipynb
```
