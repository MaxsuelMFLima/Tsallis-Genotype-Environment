# Unifying Gaussian and Cauchy Genotype–Environment Response Models within Tsallis Statistics

Research code and baseline numerical summaries supporting the manuscript **Unifying Gaussian and Cauchy Genotype–Environment Response Models within Tsallis Statistics: A Bayesian Approach**.

## Overview

We propose a symmetric genotype–environment response function based on the Tsallis generalized exponential:

$$f_q(z)=A\exp_q[-c_q((z-z_0)/h_z)^2],\qquad c_q=-\ln_q(1/2).$$

The model recovers the Gaussian response as q approaches 1 and the Cauchy response at q = 2. Its half-width at half maximum, h_z, is invariant in meaning across q. The response is a mean function, not a probability density. Gaussian observation errors are assumed separately. The mathematical unification holds regardless of which candidate model has the highest marginal likelihood.

Two empirical applications illustrate the approach:

- **Barley (Steptoe × Morex):** two parents and ten randomly selected lines; all 152 available genotypes are used to construct the reference environmental index.
- **Yellow melon:** 13 genotypes, including the commercial check Goldex (G13), evaluated in eight environments with three blocks per genotype–environment combination. The analysis uses the eight environment means per genotype.

Six candidate mean response functions are evaluated separately for each genotype using Bayesian nested sampling (UltraNest). The Gaussian, Cauchy and q-Gaussian models share identical priors on their common parameters. Model evidence is compared both across all six models and within the symmetric family, using relative Bayes factors and the rounded Jeffreys scale.

## Repository structure

| Path | Contents |
|---|---|
| `notebooks/theoretical_response.ipynb` | Analytical curves, parameter sensitivity and relative widths |
| `notebooks/barley_bayesian_analysis.ipynb` | Complete barley analysis, checkpointing and plots |
| `notebooks/melon_bayesian_analysis.ipynb` | Complete yellow melon analysis, checkpointing and plots |
| `data/README.md` | Input data provenance, format and checksums |
| `results/barley/`, `results/melon/` | Archived baseline numerical summaries |
| `results/README.md` | Definitions and scope of archived results |
| `scripts/check_repository.py` | Static Python syntax checks, analytical invariants and result coverage checks |
| `requirements.txt` | Python dependencies |
| `CITATION.cff` | Software citation metadata |
| `LICENSING.md` | Licensing and redistribution notes |

## Installation

A dedicated Python virtual environment is recommended. The original melon run recorded UltraNest 4.5.0, NumPy 2.3.5 and SciPy 1.17.0. The requirements file is not a complete frozen environment; exact versions of other dependencies were not recorded. Use a Python version compatible with these releases and the installed dependencies.

From the repository root:

```bash
python -m venv .venv
```

Activate the environment (Windows PowerShell: ` .\.venv\Scripts\Activate.ps1`; Linux/macOS: `source .venv/bin/activate`), then:

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

## Reproduce the study

1. Obtain the input data as described in [data/README.md](data/README.md). Place the corresponding file in the `notebooks/` directory. The barley notebook can also download the public CSV if it is missing.
2. Open the corresponding notebook. Run it with its own directory as the working directory. Read the configuration section before running all cells.
3. The notebook defaults to read-only inference mode (`EXECUTAR_BAYES = False`) to avoid initiating a costly computation inadvertently. For a fresh analysis, explicitly change this to `True`.
4. To process a single genotype, choose `MODO_EXECUCAO = "individual"` and set `GENOTIPO_ATUAL` to its identifier or a list of identifiers. To process all selected genotypes sequentially, choose `"automatico"`. Completed fits are saved separately and compatible checkpoints are reused.
5. After all fits finish, set `MODO_EXECUCAO = "consolidacao"` and `EXECUTAR_BAYES = False`, and rerun all cells. This generates the combined tables and figures without starting new nested sampling.

The original Portuguese configuration identifiers, model keys, directory names and machine-readable checkpoint schema are deliberately retained for compatibility. The notebook narrative and default plot labels are in English. Do not rename these identifiers when reusing existing checkpoints. The archived result tables use English column names and model labels; they are snapshots, not checkpoints.

### Main baseline settings

| Setting | Barley | Yellow melon |
|---|---:|---:|
| Genotypes analyzed | 12 | 13 |
| Environments per analyzed genotype | 16 | 8 |
| Fixed yield scale (t/ha) | 10 | 50 |
| Minimum live points | 400 | 400 |
| Target log-evidence error | 0.5 | 0.5 |
| Minimum effective sample size | 400 | 400 |
| Base inference seed | 2026 | 2026 |
| Free q prior | Uniform [1, 2] | Uniform [1, 2] |
| Residual scale prior (log-uniform, t/ha) | [0.02, 5] | [0.1, 25] |

The remaining prior bounds are specified explicitly in each notebook. The optional wider-prior configuration is provided for sensitivity analysis; its results are not part of the archived baseline. Dependencies and data checksums affect the checkpoint signature. Numerical estimates may vary with software versions and sampling.

### Output directories

Each run creates its own configuration-specific directory under `notebooks/resultados_tsallis_completo/` (barley) or `notebooks/resultados_tsallis_melao/` (melon). Look for:

- `runs/`: individual UltraNest checkpoints and posterior samples;
- `individuais/`: each genotype's tables and plots (English plots under `figuras_en/`);
- `geral/amostra_<signature>/final/`: consolidated results and plots.

Do not run two notebook instances in the same checkpoint directory. The repository intentionally excludes the full checkpoint archives and raw melon data. The existing summary CSVs can be inspected without rerunning inference.

## Numerical and scientific limitations

The baseline archive contains 150 completed fits, of which 149 passed the numerical criteria. The Steptoe quadratic fit did not pass the log-evidence error threshold. Consequently, the all-model comparisons are valid under the specified numerical criteria for 24 of the 25 genotypes; the three symmetric models pass for all 25. Rankings are conditional on the chosen likelihood and priors. Different model rankings do not invalidate the analytical nesting of Gaussian and Cauchy within the generalized function. An estimated optimum outside the observed index range is an extrapolation, and a larger q alone does not establish stability. No cross-genotype multiplication of evidences, external predictive validation, or block-level hierarchical inference is implied.

## Citation and data availability

Please cite the associated manuscript when using the methodology and acknowledge the original data sources listed in [data/README.md](data/README.md). The repository's citation metadata is provisional until publication information is available. Before redistribution, consult [LICENSING.md](LICENSING.md).

## Verification

Run `python scripts/check_repository.py` from the repository root to check notebook syntax, the exact limiting functions, invariant half-width and archived evidence coverage. These checks do not run nested sampling and do not certify full dependency compatibility.
