"""Check syntax, analytical identities, and archived result coverage without sampling."""
import csv
import json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
for path in sorted((ROOT / "notebooks").glob("*.ipynb")):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    for i, cell in enumerate(notebook["cells"]):
        if cell["cell_type"] == "code":
            compile("".join(cell["source"]), f"{path.name}:{i}", "exec")
    if "bayesian" in path.name:
        ns = {"np": np}
        exec("".join(notebook["cells"][6]["source"]), ns)
        f = ns["curva_q"]
        z = np.linspace(-4, 4, 201)
        np.testing.assert_allclose(f(z, 1, 0, 1, 1), np.exp(-np.log(2) * z**2))
        np.testing.assert_allclose(f(z, 1, 0, 1, 2), 1 / (1 + z**2))
        for q in np.linspace(1, 2, 11):
            np.testing.assert_allclose(f(np.array([-1, 0, 1]), 1, 0, 1, q), [.5, 1, .5])
            for p in [.2, .5, .8, .9]:
                half_width = ns["largura"](p, 1, q) / 2
                np.testing.assert_allclose(f(half_width, 1, 0, 1, q), p)
    print(f"PASS: {path.name}")

for crop, expected, accepted, nsymmetric in [("barley", 72, 71, 36), ("melon", 78, 78, 39)]:
    with (ROOT / "results" / crop / "evidence.csv").open() as f:
        records = list(csv.DictReader(f))
    assert len(records) == expected
    assert len({(r["genotype"], r["model"]) for r in records}) == expected
    assert sum(r["diagnostics_passed"] == "True" for r in records) == accepted
    with (ROOT / "results" / crop / "symmetric_models.csv").open() as f:
        records = list(csv.DictReader(f))
    assert len(records) == nsymmetric
    print(f"PASS: {crop}, {accepted}/{expected} numerical diagnostics; {nsymmetric} symmetric records")
print("All static and analytical checks passed. No Bayesian sampling was executed.")
