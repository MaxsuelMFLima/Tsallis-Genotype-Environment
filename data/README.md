# Input data

## Barley: Steptoe × Morex

The public phenotype data set is available as `steptoe.morex.pheno` in the R package **agridat**. The CSV used by the notebook is distributed through the Rdatasets archive:

https://vincentarelbundock.github.io/Rdatasets/csv/agridat/steptoe.morex.pheno.csv

Save the file as `notebooks/steptoe.morex.pheno.csv`. If absent, the notebook attempts to download it automatically. Required fields are `gen`, `env` and `yield` (t/ha). The reference environmental index is calculated over all available genotypes before selection. The analyzed sample comprises Steptoe, Morex, and ten lines selected without replacement using seed 2026 (see the archived selection table).

SHA-256 of the input used in the supplied analysis:

```
cfe96306ac60c2da3ef15abab263ad1f6db715b547ffad60956604b8d1ae3bc5
```

An updated download may differ in byte hash or content; use the original input to reproduce the exact analysis configuration.

## Yellow melon

The original experiment is described in de Lima et al., *Euphytica* **221**, 80 (2025), DOI: [10.1007/s10681-025-03528-1](https://doi.org/10.1007/s10681-025-03528-1). Consult the original article and its supplementary materials, or contact the corresponding author to request the plot-level data used in this analysis. The raw file is not redistributed in this repository.

Place the authorized input file at `notebooks/data_yield.txt` (the original filename `data_yield(1).txt` is also accepted). It must be a whitespace-delimited table with these headers:

```text
ENV GEN BLO YLD
```

- ENV: integer environment identifier, 1–8.
- GEN: integer genotype identifier, 1–13. G13 is the commercial check Goldex.
- BLO: integer block identifier, 1–3.
- YLD: fruit yield in t/ha.

Every combination must occur exactly once (312 rows). The notebook validates the structure and aggregates the three blocks to 104 genotype–environment means. No imputation is used.

SHA-256 of the input used in the supplied analysis:

```
18fa792b1acdf934e86c332fd30aafe5e910847773860d38eba594a72f7a0d73
```

A reconstructed or reformatted supplementary table may have a different checksum. Confirm the numeric records before treating it as equivalent. Respect the original data license and any access conditions.
