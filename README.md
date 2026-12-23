# HLTH-20079: Lean 4 Mathematical Model Formalization for HLTH-20079: HLTH-20079: Formal Mathematical Policy Theory for Reducing Alcohol Misuse (Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20079-alcohol-misuse-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20079-alcohol-misuse-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25468231.svg)](https://doi.org/10.5281/zenodo.25468231)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) resolution of the core mathematical and economic policy questions in **HLTH-20079** (Audrey L. Begun, John D. Clapp, and The Alcohol Misuse Grand Challenge Collective, *"Reducing and preventing alcohol misuse and its consequences: A Grand Challenge for social work"*, *IJADR* **5**(2), 73–83, 2016, `doi:10.7895/ijadr.v5i2.223`).

## Main Formalized Theorems (`AlcoholMisuseResolution.lean`)
1. `convex_alcohol_harm_binge_penalty`: Exact Jensen excess $k d_1^2 + k d_2^2 - 2k\bar{d}^2 = \frac{k}{2}(d_1 - d_2)^2 \ge 0$, proving binge episodes strictly amplify harm for fixed total alcohol volume.
2. `mup_heavy_drinker_targeting`: Minimum Unit Pricing imposes strictly larger proportional price increases on cheaper heavy-drinking units by $\frac{p_{\min}(p_M - p_H)}{p_H p_M} > 0$.
3. `sbirt_net_savings_iff`, `sbirt_rational_witness`: Exact SBIRT net-savings threshold and rational witness.
4. `alcohol_policy_sos_optimum`: Exact SOS optimality for prevention vs. treatment budget allocation.

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25468231](https://doi.org/10.5281/zenodo.25468231)
- **Concept DOI (all versions):** [10.5281/zenodo.25468230](https://doi.org/10.5281/zenodo.25468230)
- **Zenodo Record:** https://zenodo.org/records/25468231

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
