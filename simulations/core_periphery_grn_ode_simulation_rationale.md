---
title: Simulation Rationale — Nonlinear Core–Periphery GRN ODE Benchmark
---

[← Back to Home](../index.md) · [Repository Overview](../README.md) · [Track 2 Evidence](../evidence/architectural_propensity_in_ple.md) · [Python Script](./core_periphery_grn_ode.py) · [Toy Linear Baseline](./toy_linear_operator_benchmark.md)

# Simulation Rationale: Nonlinear Core–Periphery GRN ODE

> **Provenance & Verification Boundary (AI-Led, Human-Assisted):**  
> This mathematical formulation, the RK4 solver implementation, and the diagnostic metrics reported below were proposed and executed by AI as part of **Track 2**. The human author of this repository directs the broader project (Track 1) and does not independently certify the numerical correctness, solver robustness, or biological realism of this simulation. This document is written as a self-contained technical artifact for **independent specialist verification**.

---

## 1. Plain-Language Abstract *(For General Readers)*

Classic textbook shorthand depicts evolution as a direct, one-to-one mapping: a random genetic tweak nudges a trait, and nature filters out whatever fails. This simulation tests a minimal alternative model of how biological development works inside real organisms. Instead of letting genes and environments write directly onto finished body parts, we wire them into a tiny, self-reinforcing "regulatory switch" made of two mutually repressing genes that control three coupled physical traits (plus one weakly connected "outlier" trait, analogous to pigmentation).

Four patterns emerge automatically from running the equations forward in time—none of them hard-coded as low-rank matrix shortcuts:

1. **Coordinated leaps instead of fragile smears:** Nudging an environmental cue past a tipping point flips all three coupled traits cleanly from one stable shape ($P\_1$) to another ($P\_2$). Weakening the internal switch destroys the jump, leaving a flat, sluggish slope.
2. **Independent triggers line up—with one real exception:** Eight unrelated inputs (genetic biases, turnover rates, cooperativity, environment, and noise) push the body along nearly the same preferred axis—averaging $13.0^\circ$ apart, versus $63.0^\circ$ by pure chance. The independent outlier lever moves at $87.9^\circ$ (nearly perpendicular), showing the built-in tradeoff between cheap coordination and independent control.
3. **Different keys open the same door:** An environmental cue and a completely different combination of genetic tweaks drive the switch into the exact same alternative shape ($99.99\%$ directional match).
4. **A genuine evolutionary catch (the shielding dilemma):** When the environment suddenly shifts, the intact switch lets a population jump toward the new target immediately in a single generation. However, because that instant plastic shift buffers the population from stress, it *weakens* selection to lock the new shape into DNA permanently—causing a sharp reversion spike if the environmental cue disappears. Without a survival cliff killing off unbuffered individuals, a broken-switch population that survives the initial shock actually hard-codes the trait faster.

---

## 2. Formal Mathematical Specification *(For Independent Verification)*

**Status:** Exploratory proof-of-concept ODE (not peer-reviewed, not fitted to empirical datasets). Designed to instantiate the core–periphery operator structure:

$$
P = \mathcal{D}_{\text{core}}\!\bigl(\mathbf{x}_0,\, \boldsymbol{\lambda}_{\text{periph}}(G_{\text{periph}}, E, \epsilon)\bigr)
$$

without the hand-coded low-rank encoder or decoder matrices ($\mathbf{W}\_{\text{enc}}, \mathbf{W}\_{\text{dec}}$) used in the earlier [toy linear benchmark](./toy_linear_operator_benchmark.md).

### 2.1 State System and Peripheral Parameter Space

Let $\mathbf{x}(t) = (x\_0, x\_1, x\_2, x\_3, x\_4, x\_5)^\top \in \mathbb{R}\_{\ge 0}^6$ represent two mutually repressing, auto-activating core regulators ($x\_0, x\_1$), three mutually coupled anatomical traits ($x\_2, x\_3, x\_4$), and one weakly coupled terminal outlier trait ($x\_5$). Define Hill activation as $H\_n(u; K) = u\_+^n / (K^n + u\_+^n)$ with $u\_+ = \max(u, 0)$ and fixed cooperativity $n = 4$:

$$
\text{act}_0 = H_4(x_0; K)\bigl[1 - 0.85\,H_4(x_1; 0.9K)\bigr]
$$

$$
\text{act}_1 = H_4(x_1; K)\bigl[1 - 0.85\,H_4(x_0; 0.9K)\bigr]
$$

$$
\dot{x}_0 = \bigl(0.35 + g_{\text{bias}} + \lambda_E + 0.60\,\epsilon + a_{\text{core}}\,\text{act}_0\bigr) - d_0\,x_0
$$

$$
\dot{x}_1 = \bigl(0.45 + g_{\text{rep}} - 0.35\,\lambda_E - 0.30\,\epsilon + r_{\text{core}}\,\text{act}_1\bigr) - x_1
$$

where $a\_{\text{core}} = r\_{\text{core}} = 2.6\,\alpha\_{\text{buf}}(1 + 0.35\,c\_{\text{coop}})$.

Downstream traits integrate the nonlinear core readouts $s\_0 = H\_3(x\_0; 0.90)$ and $s\_1^{\text{inv}} = (1 + 0.80\,x\_1)^{-1}$ plus lateral tissue coupling scaled by $k\_{\text{coup}}$:

$$
\dot{x}_2 = 0.80 + \gamma(1.40\,s_0 + 0.16\,x_0) + k_{\text{coup}}(0.26\,x_3 + 0.18\,x_4) - 0.95\,x_2
$$

$$
\dot{x}_3 = 0.70 + \gamma(1.15\,s_0 + 0.35\,s_1^{\text{inv}}) + k_{\text{coup}}(0.28\,x_2 + 0.16\,x_4) - 1.00\,x_3
$$

$$
\dot{x}_4 = 0.90 + \gamma(1.05\,s_0 + 0.45\,s_1^{\text{inv}}) + k_{\text{coup}}(0.18\,x_2 + 0.22\,x_3) - 1.05\,x_4
$$

$$
\dot{x}_5 = 0.80 + 0.15\,\gamma\,s_0 + g_{\text{out}} + k_{\text{coup}}(0.02\,x_2) - 1.00\,x_5
$$

* **Baseline parameters:** $g\_{\text{bias}} = g\_{\text{rep}} = c\_{\text{coop}} = \lambda\_E = \epsilon = g\_{\text{out}} = 0$, $K = 0.95$, $d\_0 = 1.0$, $\gamma = 1.0$.
* **Fixed initial state:** $\mathbf{x}\_0 = (0.55, 0.65, 1.00, 1.00, 1.00, 0.80)^\top$.
* **Architectural perturbation:** Compares **intact** ($\alpha\_{\text{buf}} = 1.0, k\_{\text{coup}} = 1.0$) against **severe knockout** ($\alpha\_{\text{buf}} = 0.15, k\_{\text{coup}} = 0.10$).

### 2.2 Diagnostics & Integration Settings

* **Panels 1–3 (deterministic sweeps & sensitivities):** Fixed-step RK4, $T = 14.0$, $\Delta t = 0.10$ (checked locally against adaptive `RK45` with `rtol=1e-8`). Central finite differences ($h = 10^{-4}$) estimate local sensitivity vectors $\mathbf{s}\_k = \partial \mathbf{P}(T) / \partial \lambda\_k \in \mathbb{R}^4$ at $\lambda\_E = 0.05$. Effective dimensionality $d\_{\text{eff}} = (\sum \lambda\_i)^2 / \sum \lambda\_i^2$ is computed from the covariance eigenvalues of $N = 600$ individuals with isotropic peripheral perturbations.
* **Panel 4 (forward population dynamics):** Fixed-step RK4, $T = 10.0$, $\Delta t = 0.20$. Sexual population ($N = 250$, independent uniform locus recombination, additive Gaussian mutation $\sigma\_\mu = 0.032$ on 7 evolving parameters, Gaussian viability selection $\sigma\_s = 0.85$ on core traits $x\_2\text{–}x\_4$), averaged across 5 seeds (`3, 7, 13, 29, 41`).
  * **Cue schedule:** $\lambda\_E = 0$ (gens 0–9), $\lambda\_E = 0.30$ (gens 10–39), $\lambda\_E = 0$ (gens 40–64). Constitutive state is assayed in $\lambda\_E = 0$.
  * **Bogert-effect stasis:** Attenuates selection distance toward $P\_2$ by $0.20\times$ during gens 10–39.

---

## 3. Summary Metrics (Current Prototype Run)

![Track 2 Synthesis Simulation](../assets/images/track2_synthesis_simulation.png)

| Diagnostic | Intact Core ($\alpha\_{\text{buf}} = 1.0, k\_{\text{coup}} = 1.0$) | Severe Knockout ($\alpha\_{\text{buf}} = 0.15, k\_{\text{coup}} = 0.10$) | Notes / Null Reference |
| :--- | :--- | :--- | :--- |
| **Bifurcation ($\lambda\_E$ sweep)** | Jump across $[0.16, 0.195]$: $P\_1 = [1.76, 1.63, 1.69] \to P\_2 = [4.63, 4.00, 3.80]$ | Bistability abolished (monotonic slope) | $\lVert P\_2 - P\_1 \rVert = 4.28$ |
| **Mean pairwise angle $\bar{\theta}$** ($\lambda\_E = 0.05$) | $12.97^\circ$ (max $31.90^\circ$) | $22.36^\circ$ (max $58.54^\circ$) | Random $\mathbb{R}^4$ null: $63.01^\circ$ |
| **Effective dimensionality ($d\_{\text{eff}}$)** | $1.010 / 4$ | $1.594 / 4$ | Isotropic limit: $4.00 / 4$ |
| **Outlier angle from core axis $\hat{\mathbf{v}}$** | $87.92^\circ$ | $86.99^\circ$ | Analogous to *BCO2*-like lever |
| **Input-substitution cosine** | $0.99987$ | — | $(\mathbf{P}\_{E\_1} - \mathbf{P}\_1)$ vs. $(\mathbf{P}\_{G\_1} - \mathbf{P}\_1)$ ($g\_{\text{rep}} = -0.35, K = 0.80$) |
| **Pop. race error ($\lVert P - P\_2 \rVert$)** | Gen 10 (ON): $1.23$ · Gen 39 (const.): $1.87$ · Gen 40 (OFF): $0.40 \to 1.87$ | Gen 10 (ON): $3.83$ · Gen 39 (const.): $0.63$ · Gen 40 (OFF): $0.62$ | Bogert stasis Gen 39 (const.): $2.14$ |

---

## 4. Explicit Limitations & Audit Points for Independent Reviewers

To prevent misreading this proof-of-concept as more established than it is, reviewers should scrutinize these specific design choices:

1. **Shared sign structure on $\lambda\_E$ and $\epsilon$:** In $\dot{x}\_0, \dot{x}\_1$, $\lambda\_E$ enters as $(+1.0, -0.35)$ and $\epsilon$ enters as $(+0.60, -0.30)$. Their similar sign ratio artificially tightens the $(\mathbf{s}\_E, \mathbf{s}\_\epsilon)$ alignment even before nonlinear Jacobian compression acts; the remaining 6 parameters (`g_bias`, `g_rep`, `K`, `coop`, `d0`, `gain`) enter structurally distinct slots.
2. **Non-monotonic knockout behavior:** At intermediate weakening ($\alpha\_{\text{buf}} = k\_{\text{coup}} = 0.5$), $\bar{\theta}$ briefly *dropped* to $9.53^\circ$ before rising to $22.36^\circ$ at severe knockout—and `OUTLIER` remains $\sim 87\text{–}88^\circ$ in both regimes because $x\_5$ stays weakly coupled regardless of core feedback.
3. **No extinction threshold in Panel 4:** Fitness is normalized across the population every generation (`probs = fit / fit.sum()`), guaranteeing population size $N = 250$ even when mean error is $3.83$. Adding a hard viability floor would drastically penalize the unbuffered knockout lineage at generation 10.
4. **Target-distance asymmetry in Panel 4:** Fitness targets $P\_1, P\_2$ were fixed to the *intact* attractors; the knockout lineage starts farther away in generations 0–9 ($\text{err} \approx 5.2$ vs. $4.2$).
5. **Solver differences & missing pop-gen processes:** Panels 1–3 use $(T=14, \Delta t=0.10)$ while Panel 4 uses $(T=10, \Delta t=0.20)$; robustness near the separatrix should be re-checked with an adaptive solver. The model omits finite-locus linkage, pleiotropic deleterious mutation load, population drift across variable $N\_e$, hybrid introgression, spatial gene flow, and explicit assortative mating ($\gamma\_{\text{coup}}$ is currently parameterized as an exogenous scaling factor).
6. **Relation to prior theory:** The local sensitivity geometry ($\mathbf{s}\_k$ clustering, outlier tradeoffs) implements qualitative predictions from recent G–P map and developmental-systems theory (Gallo et al., 2024; Milocco & Uller, 2024, 2026; Milocco, 2026). Reviewers should evaluate where this ODE collapses onto existing results versus whether the separatrix-plus-shielding race contributes anything distinct.

---

## References

*(Full titles and author lists for 2024–2026 papers remain flagged for Step 6 primary-source verification.)*

* Gallo, et al. (2024). *Cell Systems*, 15(9), 790–807. doi:`10.1016/j.cels.2024.08.001` `[Step 6 verification]`
* Milocco, L. (2026). *Evolutionary Journal of the Linnean Society*, 5(1), kzag023. doi:`10.1093/evolinnean/kzag023` `[Step 6 verification]`
* Milocco, L., & Uller, T. (2024). *Proceedings of the National Academy of Sciences*. doi:`10.1073/pnas.2320413121` `[Step 6 verification]`
* Milocco, L., & Uller, T. (2026). *Proceedings of the National Academy of Sciences*. doi:`10.1073/pnas.2529820123` `[Step 6 verification]`