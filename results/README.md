# Archived baseline numerical results

These CSVs are exported from the provided completed analyses. They contain numerical summaries, not raw experimental observations or posterior draws. Local checkpoint paths were removed. Model labels and column headers were translated without changing the reported estimates. Jeffreys categories were derived from the archived delta log-evidence values. The barley and melon outputs are separate.

| File | Description |
|---|---|
| evidence.csv | All completed fits, numerical diagnostics, log-evidence estimates and errors |
| all_models.csv | Six-candidate comparison (blank comparison fields if any required diagnostic failed) |
| symmetric_models.csv | Separate comparison among Gaussian, Cauchy and q-Gaussian |
| q_posterior.csv | Free-q posterior mean, median, standard deviation, central credible interval and exploratory region probabilities |
| parameter_posteriors.csv | Posterior summaries, including original-unit parameters and derived widths |
| response_widths.csv | Posterior probability that the optimum or entire 80%-of-maximum interval lies within the observed environmental index range |
| endpoint_densities.csv | Estimated posterior densities at q = 1 and q = 2 from the ratios of marginal likelihoods |
| selected_genotypes.csv | Barley study selection |
| run_configuration.json | Original melon configuration, retained in its machine-readable schema |

**Notation:** logZ is the natural logarithm of the marginal likelihood, logZ_error its estimated numerical error, ESS the effective posterior sample size, MWW_converged the UltraNest insertion-order convergence indicator. CrI95_lower and CrI95_upper are central 95% credible interval bounds. Relative_BF (column relative_BF) is the evidence ratio versus the best candidate, exp(delta_logZ). K_Jeffreys is its reciprocal. The rounded Jeffreys classes are Reference (K = 1), Anecdotal (1 < K < 3), Substantial (3 ≤ K < 10), Strong (10 ≤ K < 30), Very strong (30 ≤ K < 100) and Decisive (K ≥ 100).

Posterior model probabilities assume equal prior model probabilities within the specified comparison set. Free-q region probabilities refer to q ≤ 1.1, 1.1 < q < 1.9, and q ≥ 1.9; they are not probabilities of the exact Gaussian or Cauchy endpoints. Parameter labels L90, L80 and L50 denote full response widths in original environmental-index units. A_t_ha and sigma_t_ha are measured in t/ha, and x0_indice and h_indice are the optimum and half-width in original index units. Blank fields are not zero.

Coverage: 72 barley fits (71 accepted), 78 melon fits (78 accepted). All 75 symmetric-model fits passed. The six-model comparison excludes Steptoe because the quadratic fit exceeded the numerical error tolerance; the symmetric comparison includes Steptoe. These numbers report numerical checks, not predictive validation.
