---
title: Simulation Rationale — Testing the Developmental Operator P = D[f(G, E)]
---

[← Back to Home](../index.md) · [PLE Theoretical Note](../evidence/architectural_propensity_in_ple.md) · [Python Source (`operator_d_knockout.py`)](./operator_d_knockout.py)

# Simulation Rationale: Testing the Developmental Operator $P = \mathcal{D}[f(G, E)]$

## 1. Purpose of the Simulation

In [`evidence/architectural_propensity_in_ple.md`](../evidence/architectural_propensity_in_ple.md), we formalize the genotype-to-phenotype map as an operator equation:

$$P = \mathcal{D}[u], \qquad u = f(G_{\text{periph}}, E)$$

where raw genetic and environmental inputs $u \in \mathbb{R}^N$ pass through a conserved developmental regulatory operator $\mathcal{D}$ before generating adult morphology $P \in \mathbb{R}^M$.

The companion script [`operator_d_knockout.py`](./operator_d_knockout.py) provides a minimal, reproducible numerical benchmark testing whether the four structural properties attributed to $\mathcal{D}$ behave as predicted—and whether disabling $\mathcal{D}$'s buffers reproduces the breakdown expected under our **Architecture-Disablement falsification test**.

---

## 2. Models Compared

The simulation evaluates a cohort of $5,000$ individuals across $N = 40$ genetic/environmental input loci mapping onto $M = 12$ anatomical traits (six coupled craniofacial/jaw measurements and six coupled limb/allometric measurements):

| Model Configuration | Mathematical Form | Biological Counterpart |
| :--- | :--- | :--- |
| **1. Flat "Beanbag" Mapping** | $\mathcal{D} = \mathbf{I}$ (direct projection $P_j = u_j$) | Mid-twentieth-century lookup-table idealization: each locus maps independently to a trait without coordinate compression, buffering, or threshold switches. |
| **2. Intact Developmental Operator** | $P = \mathcal{D}_{\text{intact}}[f(G, E)]$ | Conserved cis-regulatory and chromatin architecture: a low-rank coordinate encoder ($\mathbf{W}_{\text{enc}} \in \mathbb{R}^{2 \times 40}$), a 38-dimensional null space $\ker(\mathcal{D})$, a bistable threshold switch on Dial 1, and insulated module decoders ($\mathbf{W}_{\text{dec}} \in \mathbb{R}^{12 \times 2}$). |
| **3. Architecture-Disablement Knockout** | $P = \mathcal{D}_{\text{knockout}}[f(G, E)]$ | Experimental perturbation of $\mathcal{D}$ (CRISPR deletion of shadow enhancers, TAD boundary inversion, or *Hsp90* inhibition) that leaks cryptic alleles from $\ker(\mathcal{D})$ and breaks intradomain trait insulation. |

---

## 3. Mapping Mathematical Metrics to Biological Predictions

To test the operator framework quantitatively without relying on qualitative labels, the script tracks three observables across an ancestral environment ($E_0$) and a novel environment ($E_1$, which shifts primary regulatory input $u_1$ by $+1.6$ units):

1. **Effective Phenotypic Dimensionality ($d_{\text{eff}}$):**
   Computed via the participation ratio of the eigenvalues $\{\lambda_1, \dots, \lambda_M\}$ of the phenotypic covariance matrix $\mathbf{\Sigma}_P$:
   $$d_{\text{eff}} = \frac{\left(\sum_{i=1}^{M} \lambda_i\right)^2}{\sum_{i=1}^{M} \lambda_i^2}$$
   * *Prediction:* Under $\mathcal{D} = \mathbf{I}$, isotropic input noise produces isotropic trait scatter ($d_{\text{eff}} \approx 12$). Under $\mathcal{D}_{\text{intact}}$, $\mathbf{\Sigma}_P = \mathbf{D}\mathbf{\Sigma}_u\mathbf{D}^\top$ compresses phenotypic variance onto a low-dimensional manifold ($d_{\text{eff}} \le 2$). Under $\mathcal{D}_{\text{knockout}}$, loss of chromatin/enhancer insulation inflates $d_{\text{eff}}$ back toward unstructured multi-trait scatter.
2. **Stage-1 Internal Viability Rate:**
   Embryos fail prior to ecological competition if total axial regulatory load exceeds structural tolerance ($|z_1| + |z_2| \ge 4.5$) or if within-module anatomical proportions lose coordination ($\sigma_{\text{module 1}} + \sigma_{\text{module 2}} \ge 0.45$).
   * *Prediction:* Uncoordinated scatter in $\mathcal{D} = \mathbf{I}$ causes widespread developmental failure, whereas $\mathcal{D}_{\text{intact}}$ maintains high embryonic viability across both $E_0$ and $E_1$ by enforcing proportional scaling across coupled traits.
3. **Categorical Morph Induction ($P_1 \to P_2$):**
   Dial 1 incorporates a nonlinear threshold ($z_1 > 1.1$) representing a bistable transcriptional switch.
   * *Prediction:* In $E_0$, nearly all individuals express the ancestral state $P_1$ while silently accumulating standing alleles inside the 38-locus null space $\ker(\mathcal{D})$. Upon entering $E_1$, the population shifts abruptly and repeatably into the alternative functional state $P_2$ without waiting for *de novo* mutations.

---

## 4. How to Run and Interpret the Output

Run the script from the repository root using Python 3 and NumPy:

```bash
python simulations/operator_d_knockout.py

* **Computational Benchmark:** For a numerical demonstration of low-rank covariance compression ($\mathbf{\Sigma}_P = \mathbf{D}\mathbf{\Sigma}_u\mathbf{D}^\top$), null-space buffering, and the Architecture-Disablement knockout test, see [`simulations/operator_d_knockout.md`](../simulations/operator_d_knockout.md) and [`simulations/operator_d_knockout.py`](../simulations/operator_d_knockout.py).
