---
title: Supporting Evidence — Developmental Architecture as an Operator in Plasticity-Led Evolution
---

[← Back to Home](../index.md) · [Full Manuscript](../beyond_beanbag_gradualism_draft_manuscript.md) · [Repeating Strata](./repeating_strata_of_plasticity.md) · [Simulation Rationale](../simulations/operator_d_knockout.md) · [Python Code](../simulations/operator_d_knockout.py)

# Supporting Evidence: Developmental Architecture as an Operator in Plasticity-Led Evolution

## 1. Situating the Operator Inside Genotype-to-Phenotype Map Theory

In the main manuscript, we trace how mid-twentieth-century textbook pedagogy simplified the genotype-to-phenotype (G–P) map into a flat lookup table while bracketing out developmental organization. In contemporary theoretical biology, however, that flat caricature has long been replaced by mature mathematical treatments of the general G–P map:

$$
P = \Phi(G, E)
$$

Two distinctions anchor this technical note and prevent it from overclaiming against modern theory:

1. **$P = \Phi(G, E)$ is an unrestricted schema, not a theorem.** It imposes no structural constraints on how genetic ($G$) and environmental ($E$) variables map to phenotype ($P$). As a consequence, writing $P = D(G, E)$ without structural restrictions merely relabels $\Phi$, and even an unconstrained composition $P = \mathcal{D}[f(G, E)]$ is trivially recoverable inside $\Phi$ (by taking $f = \mathrm{id}$ and $\mathcal{D} = \Phi$).
2. **To expand on existing theory, the developmental operator must be a proper, falsifiable subclass ($\mathcal{D}\_{\text{core}} \subsetneq \Phi$).** It must make risky structural commitments that rule out outcomes an unrestricted $\Phi(G, E)$ allows—and specify measurable perturbation signatures that falsify the factorization itself.

### Mapping the Earlier Repository Shorthand Onto Current G–P Theory

| Formulation | Status in This Repository | Mathematical & Theoretical Standing |
| :--- | :--- | :--- |
| **$P = f(G, E)$** *(pedagogical shorthand)* | Track 1 historical target | Useful for short-term heritability accounting, but omits developmental dynamics and treats coordinated anatomy as a black box. |
| **$P = f(D, G, E)$** *(earlier placeholder)* | Retired as formal model | Names development ($D$) without specifying causal order, timescale separation, or mathematical restrictions—leaving room for post-hoc storytelling. |
| **$P = \Phi(G, E)$** *(general G–P map)* | Contemporary umbrella schema | Encompasses all deterministic genotype–environment–phenotype maps, including nonlinear epistasis, developmental constraints, and neutral networks. |
| **$P = \mathcal{D}\_{\text{core}}(\mathbf{x}\_0, \boldsymbol{\lambda}\_{\text{periph}}(G\_{\text{periph}}, E, \epsilon))$** | **Track 2 falsifiable subclass** | Specializes $\Phi$ via core–periphery timescale separation, two-step parameter decomposition, clustered core-Jacobian sensitivities, discrete fold transitions, and ecological–reproductive feedback. |

### Where This Note Sits Within the Contemporary Mathematical Landscape

Modern G–P map theory already spans several intersecting quantitative traditions, meaning neither developmental bias nor low-dimensional compression is claimed as novel here:

| Tradition / Key Work | Mathematical Structure | What It Already Establishes |
| :--- | :--- | :--- |
| **Multivariate Phenotype Landscapes** — Rice (2002) | Smooth nonlinear maps $\phi(u)$ expanded via higher-order tensor derivatives | Models epistasis, dominance, skewness, and canalization without assuming linearity. |
| **Structural / Biophysical G–P Maps** — Wagner & Altenberg (1996); Manrubia et al. (2021) | Discrete, many-to-one sequence-to-structure maps with neutral networks and variational modularity | Establishes phenotypic bias, robustness, and evolvability in biophysical systems (e.g., RNA, proteins). |
| **Plasticity & Alignment in GRNs** — Draghi & Whitlock (2012); Ng & Kinjo (2023) | Dynamical gene regulatory networks (GRNs) responding to cues and changing environments | Shows that mutational variance aligns with environmental axes and that plasticity-led evolution emerges from complex GRNs. |
| **Evo-Devo Dynamics** — Alberch (1991); González-Forero (2023, 2026 preprint) | Recursive age-structured state maps coupling genotype, phenotype, environment, and social interaction | Propagates genetic covariance mechanistically through developmental trajectories (extended to multilocus sexual genetics in the 2026 preprint). |
| **Core–Periphery & Two-Step Decomposition** — Gallo et al. (2024); Milocco & Uller (2024, 2026); Milocco (2026) | Separates a conserved dynamical core from peripheral parameters ($\boldsymbol{\lambda}$); splits G–P into genotype $\to \boldsymbol{\lambda} \to$ phenotype; coarse-grains by evolutionary timescale | Formalizes why perturbations of genetic, environmental, and stochastic origin collapse onto low-dimensional directions across micro- and macroevolutionary horizons. |
| **Empirical Low-Rank G–P–F Factorization** — Kinsler et al. (2020); Petti et al. (2023); Ghosh et al. (2026) | Low-dimensional sparse matrix factorization of mutant fitness across divergent environments | Empirically recovers latent phenotypic dimensions and tests whether pleiotropic axes shift or expand across environments. |

### The Bounded Research Question

Building explicitly on the **core–periphery and two-step decomposition** tradition—rather than restating developmental bias or plasticity-first evolution as new principles—this note targets three specific seams left open by current theory:

> 1. **Factorizability breakdown:** What measurable perturbation test distinguishes a true core–periphery operator from an irreducible $\Phi(G, E)$?
> 2. **From local sensitivities to discrete speciation:** How do clustered developmental sensitivities and global threshold crossings interact with ecological–reproductive feedback to separate Bogert-effect stasis from rapid barrier coupling?
> 3. **Pre-registered route prediction:** Under matched demography, ecological divergence, and standing variation, can measurable architectural features predict in advance when plasticity-led accommodation outcompetes polygenic standing variation or *de novo* coding mutation?

---

## 2. Grounding in Established Prior Art

Alongside the formal G–P literature above, this framework explicitly credits the core conceptual foundations of **Plasticity-Led Evolution (PLE)** and **Evolutionary Developmental Biology (Evo-Devo)**:

* **Canalization and Genetic Assimilation (Waddington, 1942, 1953):** Demonstrated that developmental pathways buffer minor perturbations while channeling stronger shifts along repeatable tracks that selection can stabilize.
* **Developmental Constraints and Nonlinear G–P Maps (Alberch, 1982, 1991):** Formalized threshold dynamics and inaccessible regions of morphospace emerging from developmental mechanics.
* **Developmental Plasticity and Genetic Accommodation (West-Eberhard, 2003):** Established how environmentally or behaviorally induced phenotypes can initiate adaptive divergence, with selection subsequently adjusting allele frequencies to refine and stabilize expression.
* **Facilitated Variation (Kirschner & Gerhart, 2005):** Highlighted how conserved core processes linked by weak regulatory connections permit small genetic shifts to generate coordinated, viable phenotypic changes.
* **Empirical Criteria for PLE (Levis & Pfennig, 2016):** Defined the four-part empirical standard in natural populations: (1) ancestral plasticity in proxy lineages, (2) release of cryptic genetic variation upon induction, (3) evolutionary refinement or accommodation in derived lineages, and (4) adaptive divergence.

---

## 3. Core–Periphery Decomposition and Developmental Parameters ($\boldsymbol{\lambda}$)

### 3.1 Parameters Versus States in Dynamical Development

Following Gallo et al. (2024), Milocco & Uller (2024, 2026), and Milocco (2026), organismal development is modeled as a smooth dynamical system generating a phenotypic state trajectory $\mathbf{x}(t)$ over developmental time $t$ from an initial condition $\mathbf{x}\_0$:

$$
\dot{\mathbf{x}} = \mathbf{f}(t, \mathbf{x}, \boldsymbol{\lambda}), \qquad \mathbf{x}(t_0) = \mathbf{x}_0
$$

The vector of **developmental parameters** ($\boldsymbol{\lambda}$) provides the exact mathematical hinge separating conserved internal dynamics from fast genetic and environmental variation:

* **Constant within development, variable across individuals:** Unlike state variables $\mathbf{x}(t)$, entries of $\boldsymbol{\lambda}$ do not evolve dynamically during a single individual's developmental trajectory.
* **Origin-agnostic (unifies $G$ and $E$):** $\boldsymbol{\lambda}$ places genetic parameters (such as cofactor binding affinity modulating gene expression) and environmental parameters (such as temperature or salinity) inside the same parameter space.
* **Core–periphery biological separation:** In Gallo et al. (2024)—as synthesized by Milocco (2026)—the **core** is a self-organizing dynamical subsystem (for example, actomyosin mechanics, Rho GTPases, gastrulation, or Turing reaction–diffusion networks) carrying a conserved interaction logic and a characteristic repertoire of reachable outputs. The **periphery** configures that core by setting its initial conditions ($\mathbf{x}\_0$), boundary conditions (such as tissue geometry), and parameter values ($\boldsymbol{\lambda}$), including diffusion coefficients, production rates, and upstream expression levels. Milocco (2026) notes that this organization has been documented in digit patterning, mammalian teeth, pigmentation patterns, and one-carbon metabolism.

### 3.2 The Two-Step Decomposition (Milocco & Uller, 2026)

To connect developmental dynamics directly to quantitative genetics, Milocco & Uller (2026) factor the G–P map into two sequential stages:

1. **Step 1 — Genotype $\longrightarrow$ Developmental Parameters ($\boldsymbol{\lambda}$):** As a baseline, genotypes map **additively** onto $\boldsymbol{\lambda}$. For a single biallelic locus ($B/b$) with $\gamma = \lambda\_{BB} - \lambda\_{Bb}$, the alternative homozygote sits symmetrically at $\lambda\_{bb} - \lambda\_{Bb} = -\gamma$.
2. **Step 2 — Developmental Parameters ($\boldsymbol{\lambda}$) $\longrightarrow$ Phenotype ($\mathbf{x}(t, \boldsymbol{\lambda})$):** Nonlinear quantitative-genetic phenomena—such as **dominance**—emerge dynamically as $\boldsymbol{\lambda}$ passes through $\mathbf{f}$.

For small perturbations around a reference parameter vector $\boldsymbol{\lambda}^{\ast}$, the local **sensitivity vector** for parameter $\lambda\_k$ is:

$$
\mathbf{s}_k(t) = \left.\frac{\partial \mathbf{x}(t, \boldsymbol{\lambda})}{\partial \lambda_k}\right|_{\boldsymbol{\lambda} = \boldsymbol{\lambda}^{\ast}}
$$

Along the reference developmental trajectory, $\mathbf{s}\_k(t)$ obeys the linear variational equation:

$$
\dot{\mathbf{s}}_k(t) = \mathbf{A}(t, \boldsymbol{\lambda}^{\ast}) \thinspace \mathbf{s}_k(t) + \mathbf{b}_k(t, \boldsymbol{\lambda}^{\ast}), \qquad \mathbf{s}_k(t_0) = \mathbf{0}
$$

where $\mathbf{A}(t, \boldsymbol{\lambda}^{\ast}) = \partial \mathbf{f} / \partial \mathbf{x}$ is the **core Jacobian** (capturing internal dynamical couplings among developmental states) and $\mathbf{b}\_k(t, \boldsymbol{\lambda}^{\ast}) = \partial \mathbf{f} / \partial \lambda\_k$ is the direct forcing exerted by parameter $\lambda\_k$.

Expanding $\mathbf{x}(t, \boldsymbol{\lambda})$ in a Taylor series around $\boldsymbol{\lambda}^{\ast}$ (valid for **sufficiently small perturbations over a finite developmental window**) expresses classical quantitative-genetic quantities directly in terms of developmental sensitivities:

* **Additive value** *(odd-order terms only)*:

  $$
  \mathbf{a}(t) = \frac{\mathbf{x}_{BB}(t) - \mathbf{x}_{bb}(t)}{2} = \mathbf{s}(t)\gamma + \cdots
  $$

* **Dominance deviation** *(even-order terms only, emerging from curvature $\mathbf{s}^{(1)}(t)$ of Step 2)*:

  $$
  \mathbf{d}(t) = \mathbf{x}_{Bb}(t) - \frac{\mathbf{x}_{BB}(t) + \mathbf{x}_{bb}(t)}{2} = -\mathbf{s}^{(1)}(t)\frac{\gamma^2}{2} - \cdots
  $$

* **Average effect of allele substitution** *(random mating; allele frequencies $p, q$)*:

  $$
  \boldsymbol{\alpha}(t) = \mathbf{a}(t) + \mathbf{d}(t)(q - p) = \mathbf{s}(t)\gamma - (q - p)\mathbf{s}^{(1)}(t)\frac{\gamma^2}{2} + \cdots
  $$

* **Single-locus additive genetic covariance** *(Hardy–Weinberg equilibrium, small effects on $\boldsymbol{\lambda}$)*:

  $$
  \mathbf{G}_i(t) \approx 2p_i q_i \gamma_i^2 \thinspace \mathbf{s}_{w_i}(t)\mathbf{s}_{w_i}^{\top}(t) = \sigma_i^2 \thinspace \mathbf{s}_{w_i}(t)\mathbf{s}_{w_i}^{\top}(t)
  $$

Here $\sigma\_i^2 = 2p\_i q\_i \gamma\_i^2$ isolates population-genetic variance in **parameter space** (Step 1), while the rank-1 outer product $\mathbf{s}\_{w\_i}(t)\mathbf{s}\_{w\_i}^{\top}(t)$ projects that variance onto **phenotypic directions** determined by developmental dynamics (Step 2).

### 3.3 Three-Tier Timescale Coarse-Graining (Milocco, 2026)

Milocco (2026) organizes core–periphery predictions by which parameters remain approximately constant on a given evolutionary horizon:

1. **Short timescale (Quantitative Genetics):** Response to selection ($\Delta\bar{\mathbf{z}} = \mathbf{G}\boldsymbol{\beta}$), valid while $\mathbf{G}$ remains approximately fixed.
2. **Intermediate timescale (*Adjacent Possible*):** Small perturbations around the population's current $\boldsymbol{\lambda}^{\ast}$—the exact regime governed by local sensitivities $\mathbf{s}\_k(t)$ and directional alignment.
3. **Long timescale (*Global Possible*):** The broader phenotypic repertoire accessible by varying peripheral parameters ($\boldsymbol{\lambda}\_{\text{periph}}, \mathbf{x}\_0$) across a conserved core architecture, anchored below by invariant physical and metabolic constants.

### 3.4 Upgrading the Operator Equation

Replacing the earlier unspecified bottleneck $u = f(G\_{\text{periph}}, E)$ with explicit peripheral parameters and developmental noise ($\epsilon$) yields a mathematically sharper, more defensible operator equation:

$$
P = \mathcal{D}_{\text{core}}\bigl(\mathbf{x}_0, \thinspace \boldsymbol{\lambda}_{\text{periph}}(G_{\text{periph}}, E, \epsilon)\bigr)
$$

This formulation retains the explicit inclusion of developmental noise $\epsilon$ (critical because empirical diagnostics compare alignment across mutational, environmental, and fluctuating-asymmetry variance) while clarifying that **distinct parameters do not have to pass through a single scalar funnel**: each $\lambda\_k$ carries its own direct push $\mathbf{b}\_k$, and alignment emerges through the shared core Jacobian $\mathbf{A}$ (or, in special cases, direct convergence onto the same parameter $\lambda\_G \approx \lambda\_E$).

Across both local and global regimes, the four structural signatures of $\mathcal{D}\_{\text{core}}$ translate cleanly into dynamical-systems language:

| Structural Property | Dynamical Definition | Biological Mechanism | Falsifiable Signature |
| :--- | :--- | :--- | :--- |
| **1. Anisotropic Low-Rank Compression** | Dominant modes of $\mathbf{A}$ compress sensitivity vectors $\mathbf{s}\_k(t)$ onto a low-dimensional subspace ($r \ll \dim \boldsymbol{\lambda}, \dim P$) | Conserved coordinate scaffolds (*Hox* axes, modular signaling dials such as *BMP4*, *Calmodulin*, *Distal-less*) and self-organizing morphogenetic cores | Mutational, environmental, and stochastic perturbations collapse onto correlated, repeatable anatomical axes rather than isotropic scatter. |
| **2. Non-Trivial Kernel ($\ker(\mathcal{D}\_{\text{core}}) \neq \lbrace 0 \rbrace$)** | Parameter shifts $\Delta\boldsymbol{\lambda}$ leaving the end-state attractor unchanged (including cross-parameter cancellation; see §4) | Canalization, redundant shadow enhancers, chromatin domain insulation (TADs), and folding chaperones (*Hsp90*) | Standing alleles accumulate silently inside buffered directions and release phenotypic variance upon buffer perturbation or severe stress. |
| **3. Viability Domain Restriction ($\Omega\_{\text{viable}}$)** | Trajectories initialized or perturbed outside $\Omega\_{\text{viable}}$ fail to reach a viable adult state | Internal developmental viability selection enforced by recursive GRN kernels and generative entrenchment (see [`repeating_strata_of_plasticity.md`](./repeating_strata_of_plasticity.md)) | Perturbations to core axial patterning trigger early developmental arrest far more often than edits to peripheral parameters. |
| **4. Piecewise Nonlinear Thresholds (*Global Possible*)** | Bifurcation boundaries (separatrices) partition $\Omega\_{\text{viable}}$ into discrete attractor basins $\lbrace P\_1, P\_2, \dots \rbrace$ | Bistable transcriptional switches (e.g., *Kr-h1* / *E93* in insect metamorphosis, hormonal polyphenism thresholds) | Continuous variation in $\boldsymbol{\lambda}\_{\text{periph}}$ produces abrupt, repeatable shifts between discrete viable phenotypes rather than unstructured intermediates. |

---

## 4. Sensitivity-Vector Clustering, Perturbation Efficiency, and Outlier Parameters

Testing the sensitivity ODE on a **3D tooth-morphogenesis model** (evaluating **8 sensitivity vectors** at **8,000 developmental iterations** across a **4-dimensional trait space**), Milocco & Uller (2026) found that distinct developmental sensitivity vectors cluster at **significantly smaller angles** than random vectors—meaning independent parameters push morphology along aligned directions, which the authors trace to properties of the core Jacobian $\mathbf{A}$.

### 4.1 First-Order Geometry and Three Perturbation-Management Efficiencies

Suppose developmental sensitivity vectors $\mathbf{s}\_k(t)$ cluster at small angles $\theta\_k$ around a shared unit direction $\hat{\mathbf{v}}$. Decomposing each vector into its component along $\hat{\mathbf{v}}$ and an orthogonal residual gives, for a small multi-parameter perturbation $\Delta\boldsymbol{\lambda}$:

$$
\Delta\mathbf{x}(t) \approx \hat{\mathbf{v}}\sum_k \lVert \mathbf{s}_k(t) \rVert \cos(\theta_k) \thinspace \Delta\lambda_k + \mathbf{r}_\perp, \qquad \lVert \mathbf{r}_\perp \rVert \le \sum_k \lVert \mathbf{s}_k(t) \rVert \thinspace |\sin(\theta_k)| \thinspace |\Delta\lambda_k|
$$

When $\theta\_k$ is small, the off-axis leak $\mathbf{r}\_{\perp}$ stays small and perturbation traffic collapses onto $\hat{\mathbf{v}}$. That geometry yields three concrete efficiencies for buffering and evolutionary stabilization:

1. **Shared Buffering and Cross-Parameter Cancellation (Low-Cost Canalization):** Rather than requiring one independent buffer per orthogonal parameter direction, a single downstream damper or threshold clamp along $\hat{\mathbf{v}}$ simultaneously attenuates perturbations arriving from diverse genetic, environmental, and stochastic sources. Moreover, whenever $\mathbf{s}\_1 \approx c \thinspace \mathbf{s}\_2$ ($c \neq 0$), a perturbation $\Delta\lambda\_1$ can be neutralized by an opposing shift $\Delta\lambda\_2 \approx -c \thinspace \Delta\lambda\_1$ in a *completely different* parameter—without altering the original gene or biochemical step. This supplies a mechanistic realization of the null space $\ker(\mathcal{D}\_{\text{core}})$.
2. **Generalized Input Substitution (Expanded Mutational Target):** Genetic accommodation no longer requires a peripheral allele to alter the exact same parameter perturbed by the environment ($\lambda\_G \approx \lambda\_E$). Angle clustering relaxes this to **phenotypic convergence across clustered parameters** ($\mathbf{s}\_G \thinspace \Delta\lambda\_G \approx \mathbf{s}\_E \thinspace \Delta\lambda\_E$), widening the pool of standing alleles able to substitute constructively for an environmental cue along $\hat{\mathbf{v}}$.
3. **Constructive Variance Stacking ($\mathbf{G}$-Matrix Gain):** Under linkage equilibrium across independent single-locus contributions, $\mathbf{G}(t) \approx \sum\_i \sigma\_i^2 \thinspace \mathbf{s}\_{w\_i}(t)\mathbf{s}\_{w\_i}^{\top}(t)$. When sensitivity vectors cluster around $\hat{\mathbf{v}}$, those rank-1 projections add constructively instead of scattering thinly across trait dimensions—amplifying the response to selection ($\Delta\bar{\mathbf{z}} = \mathbf{G}\boldsymbol{\beta}$) per unit of parameter variance whenever selection aligns with $\hat{\mathbf{v}}$.

### 4.2 Four Guardrails and the Role of Outlier Parameters

To avoid overstating sensitivity clustering or reintroducing teleological assumptions, four explicit constraints govern this claim:

* **The Alignment–Controllability Tradeoff (Why Outliers Matter):** Tight clustering makes governing movement *along* $\hat{\mathbf{v}}$ efficient, but eliminates independent levers *off* $\hat{\mathbf{v}}$. Outlier parameters—such as **parameter 1 (epithelial growth rate)** in Milocco & Uller's (2026) tooth model, or the pigmentation gene ***BCO2*** highlighted by Milocco & Uller (2024)—are therefore essential for independent trait adjustment and help explain why parallel genetic evolution sometimes repeatedly targets specific non-aligned loci.
* **Efficiency Is Direction-Blind:** Clustering lowers the cost of moving or clamping along $\hat{\mathbf{v}}$, not the cost of reaching *arbitrary* ecological optima. If selection acts orthogonally to $\hat{\mathbf{v}}$, clustering becomes a genetic line of least resistance that impedes divergence; when paired with buffering during environmental change, it reinforces **Bogert-effect stasis** just as efficiently as unbuffered switches enable rapid shifts.
* **Dynamical Property Before Functional Optimization:** Because Milocco & Uller trace $\mathbf{s}\_k$ clustering to the core Jacobian $\mathbf{A}$, aligned modes arise naturally from coupled dynamical networks. Clustering should be framed strictly as an **enabling dynamical property** that subsequent selection can exploit for canalization or switching—never as a pre-planned design.
* **Local Validity and Empirical Scope:** Sensitivity vectors $\mathbf{s}\_k(t)$ are first-order local derivatives valid for small perturbations over finite developmental windows, and the 2026 alignment test comes from one specific 3D tooth-morphogenesis model (8 parameters, 4D trait space). Whether clustering persists across global bifurcation thresholds (polyphenisms) or collapses under regulatory-buffer perturbations (shadow-enhancer deletion, TAD boundary inversion, *Hsp90* inhibition) remains an **open, directly testable hypothesis** (§6).

---

## 5. From $\boldsymbol{\lambda}$-Space to Discrete Accommodation and Speciation

Existing dynamical G–P models (Milocco & Uller, 2024, 2026; González-Forero, 2023, 2026 preprint) primarily track smooth local sensitivities or continuous multivariate trajectories, while low-rank empirical factorizations (e.g., Ghosh et al., 2026) test fitness dimensions in *Saccharomyces* environments rather than morphological speciation. Extending core–periphery mechanics to rapid adaptive radiation requires explicitly connecting **adjacent-possible alignment** to **global-possible fold crossings** and **ecological–reproductive feedback**.

### 5.1 Plastic Induction and Input Substitution in $\boldsymbol{\lambda}$-Space

1. **Plastic Induction Across a Separatrix:** An ancestral lineage ($G\_0$) in environment $E\_0$ occupies an attractor $P\_1 = \mathcal{D}\_{\text{core}}(\mathbf{x}\_0, \boldsymbol{\lambda}\_{\text{periph}}(G\_0, E\_0))$. Upon entering $E\_1$, the environmental shift drives $\boldsymbol{\lambda}\_{\text{periph}}(G\_0, E\_1)$ across a bifurcation threshold of $\mathcal{D}\_{\text{core}}$ into an alternative viable attractor $P\_2$.
2. **Constitutive Accommodation via Input Substitution:** To stabilize $P\_2$ constitutively even when $E\_1$ fluctuates, selection does not need to rewrite $\mathcal{D}\_{\text{core}}$. It only needs to shift standing peripheral alleles ($G\_0 \to G\_1$) so that $\boldsymbol{\lambda}\_{\text{periph}}(G\_1, E\_0)$ reaches the *same* side of the separatrix—either via **direct parameter substitution** ($\boldsymbol{\lambda}\_{\text{periph}}(G\_1, E\_0) \approx \boldsymbol{\lambda}\_{\text{periph}}(G\_0, E\_1)$) or, under clustered sensitivities, via **generalized convergence** along the shared axis $\hat{\mathbf{v}}$ ($\mathbf{s}\_G \thinspace \Delta\lambda\_G \approx \mathbf{s}\_E \thinspace \Delta\lambda\_E$).

### 5.2 Boundary Conditions: Bogert Effect, Feedback, and Deep-Time Mutability

* **Ecological–Reproductive Feedback ($\mathcal{M}$) and the Bogert Effect:** Phenotypic buffering frequently *shields* underlying alleles from selection and **slows** genetic divergence (Bogert, 1949). Closing the evolutionary loop requires an explicit feedback map $\mathcal{M}: P \to (E', \text{mating})$. Plasticity transitions from a homeostatic brake to a speciation accelerator primarily when the induced state $P\_2$ alters realized ecology ($E'$) or couples directly to assortative mating or habitat-choice cues (e.g., beak geometry shifting vocal resonance, or host-plant preference setting mating site).
* **Deep-Time Evolution of $\mathcal{D}\_{\text{core}}$:** Over hundreds of millions of years, rare core-network rearrangements or whole-genome duplications rewrite the operator itself ($\mathcal{D}\_{\text{core}} \to \mathcal{D}\_{\text{core}}'$—for instance, the origin of neural crest migration or holometabolous imaginal discs). The core–periphery factorization therefore holds as a **quasi-static approximation** across microevolutionary and adaptive-radiation timescales, not across arbitrary macroevolutionary depths.

### 5.3 Defining *Architectural Accommodation Propensity* ($\mathcal{A}\_D$)

To operationalize route prediction prior to radiation without post-hoc labels, we retain the pre-registered, multiplicative comparative index—so that collapse in any single term stalls plasticity-led speciation (capturing Bogert-effect stasis when $\gamma\_{\text{coup}} \approx 0$):

$$
\mathcal{A}_D = \alpha_{\text{mod}} \cdot \beta_{\text{buf}} \cdot \gamma_{\text{coup}}
$$

* **$\alpha\_{\text{mod}}$ *(Attractor Accessibility and Low-Rank Modularity)*:** Quantified from pre-measured regulatory topology—enhancer modularity, TAD boundary insulation, bistable switch motifs, and sensitivity-vector clustering ($\bar{\theta}$)—determining how readily peripheral shifts move along shared axes across discrete, viable thresholds without disrupting core axial patterning.
* **$\beta\_{\text{buf}}$ *(Cryptic Capacitance)*:** Quantified from redundant shadow enhancers, chaperone buffering (*Hsp90*), and standing peripheral variation held inside $\ker(\mathcal{D}\_{\text{core}})$ (including cross-parameter cancellation capacity), governing the reserve pool available for rapid generalized input substitution.
* **$\gamma\_{\text{coup}}$ *(Ecological–Reproductive Coupling)*:** Quantified from the coupling map $\mathcal{M}: P \to (E', \text{mating})$—whether the induced phenotype directly shifts niche exposure, habitat choice, or assortative mating cues (Bogert-effect escape).

---

## 6. Factorizability Breakdown, Falsifiable Hypothesis, and Six-Test Protocol

### Primary Hypothesis

> **At matched ecological divergence, effective population size ($N\_e$), divergence time, geography, and standing genetic variation, lineages with higher pre-registered $\mathcal{A}\_D$ (ancestral categorical reaction norms, clustered core-Jacobian sensitivities, buffered cryptic variance, and positive barrier coupling) will exhibit faster genetic accommodation, stronger reproductive barrier coupling, and more persistent speciation than sister lineages diverging primarily via diffuse polygenic standing variation or *de novo* coding mutations.**

### Quantitative Factorizability-Breakdown Diagnostics

Two measurable signatures directly test whether the core–periphery factorization holds—and catch the exact moment it fails under perturbation:

1. **Chain-Rule Subspace Alignment (Cross-Modal Overlap):** Writing the local Jacobians of the full G–P map with respect to peripheral genetics ($J\_G\Phi$), environment ($J\_E\Phi$), and developmental noise ($J\_{\epsilon}\Phi$), a factored core–periphery operator forces their dominant column spaces—and local $G \times E$ interaction terms—to align within the shared subspace set by the core Jacobian $\mathbf{A}$ (aside from identifiable outlier parameters such as *BCO2*). Orthogonal divergence between $\operatorname{col}(J\_G\Phi)$, $\operatorname{col}(J\_E\Phi)$, and $\operatorname{col}(J\_{\epsilon}\Phi)$—or $G \times E$ curvature leaking off that subspace—falsifies simple factorization.
2. **Paired Knockout Metrics ($d\_{\text{eff}}$ + $\bar{\theta}$ + Orthogonal Leak):** Perturbing buffering components of $\mathcal{D}\_{\text{core}}$ should simultaneously (a) inflate global effective phenotypic dimensionality ($d\_{\text{eff}}$, participation ratio of phenotypic covariance eigenvalues—sensitive across discrete thresholds), (b) widen the mean pairwise angle $\bar{\theta}$ among local sensitivity vectors $\mathbf{s}\_k(t)$, and (c) elevate the off-axis leak ratio $\lVert \mathbf{r}\_{\perp} \rVert / \lVert \Delta\mathbf{x} \rVert$.

### Six-Test Empirical Protocol

1. **Pre-Registered Network Topology & Sensitivity Test:** Measure architectural features of $\mathcal{D}\_{\text{core}}$ (*Hox* collinearity, TAD insulation, shadow-enhancer counts, bistable GRN motifs) and estimate local sensitivity-vector angles ($\bar{\theta}$) plus putative outlier parameters *before* inspecting radiation outcomes, predicting expected discrete attractors, shared phenotypic axes, and candidate cis-regulatory targets.
2. **Regulatory-Buffer Perturbation (Knockout) Test:** Disrupt buffering components of $\mathcal{D}\_{\text{core}}$ (shadow-enhancer deletion, TAD boundary inversion, or *Hsp90* inhibition) in tractable model systems and test whether $\ker(\mathcal{D}\_{\text{core}})$ shrinks, $d\_{\text{eff}}$ spikes, sensitivity angles $\bar{\theta}$ widen, and $\operatorname{col}(J\_G\Phi)$ decouples from $\operatorname{col}(J\_E\Phi)$.
3. **Ancestral-State Proxy Reconstruction & Input-Substitution Test:** Verify in ancestral proxy lineages that derived constitutive phenotypes existed as environmentally induced states prior to fixation, and test whether evolved peripheral alleles reproduce the induced morph by crossing the *same* bifurcation threshold ($\mathbf{s}\_G \thinspace \Delta\lambda\_G \approx \mathbf{s}\_E \thinspace \Delta\lambda\_E$).
4. **Matched-Route Experimental Evolution:** Expose populations matched for standing variation but differing in developmental modularity and switch topology to identical divergent selective regimes, comparing accommodation tempo, repeatability, and off-axis pleiotropic constraints.
5. **Comparative Sister-Clade Modeling:** Apply state-dependent diversification models (HiSSE) and genomic divergence scans ($F\_{ST}$ and $d\_{XY}$) across sister clades differing in developmental modularity while controlling for divergence time, $N\_e$, gene flow, and geography.
6. **Competing-Model Route Inference:** Fit *de novo* mutation, polygenic standing variation, hybrid introgression, $\mathcal{D}\_{\text{core}}$-mediated plasticity-led accommodation, and neutral models simultaneously against identical time-series genomic and phenotypic datasets.

* **Tractable Model Systems:** Threespine sticklebacks (*Gasterosteus aculeatus*), spadefoot toads (*Spea*), African rift-lake cichlids, host-shift insects (*Rhagoletis* and nymphalid butterflies), *Saccharomyces* yeast (low-rank G–P–F mapping), parallel plant ecotypes, and Galápagos finches (*Geospiza*).
* **Computational Benchmark Status & Upgrade Path:** The current repository scripts ([`simulations/operator_d_knockout.md`](../simulations/operator_d_knockout.md) and [`simulations/operator_d_knockout.py`](../simulations/operator_d_knockout.py)) serve strictly as an **illustrative toy benchmark**: because the low-rank encoder/decoder matrices and threshold switch are hand-coded, they verify mathematical properties built in by construction rather than emergent evolution. Upgrading this benchmark (Roadmap Step 8) requires replacing the static matrices with a small nonlinear dynamical core (ODE or GRN) whose Jacobian $\mathbf{A}$ produces sensitivity clustering endogenously, adding an explicit outlier parameter, computing $\bar{\theta}$ and $\operatorname{col}(J\_G\Phi)$ vs. $\operatorname{col}(J\_E\Phi)$ overlap, and competing *de novo*, standing-variation, introgression, and plasticity-led routes under identical demographic regimes.

---

## 7. Model Discrimination Matrix

Rigorous evaluation must distinguish not only against the outdated flat lookup table ($P = f(G, E)$), but across **four competing explanatory tiers**:

| Empirical Outcome | Unrestricted / Irreducible $\Phi(G, E)$ | Descriptive $P = f(D, G, E)$ Only | Local Core–Periphery Only (Milocco & Uller) | Full Operator + Barrier Coupling ($\mathcal{A}\_D$) |
| :--- | :--- | :--- | :--- | :--- |
| **Alignment of $J\_G\Phi$, $J\_E\Phi$, $J\_{\epsilon}\Phi$ & $G \times E$** | Weak, orthogonal, or shifts unpredictably across environments | Noted post-hoc without a shared bottleneck or angle prediction | Small $\bar{\theta}$ locally around $\boldsymbol{\lambda}^{\ast}$, with identifiable outlier parameters (e.g., *BCO2*) | Local clustering holds *and* persists across the discrete induced-to-constitutive transition |
| **Buffer Knockout ($d\_{\text{eff}}$, $\bar{\theta}$, leak ratio)** | No systematic rank jump or angle widening (or erratic system-specific changes) | Qualitative disruption without predicted subspace decoupling | Not specified as a global threshold-collapse test | Simultaneous spike in $d\_{\text{eff}}$, widening of $\bar{\theta}$, rise in $\lVert \mathbf{r}\_{\perp} \rVert / \lVert \Delta\mathbf{x} \rVert$, and cross-modal decoupling |
| **Input Substitution Across Threshold** | Genetic and environmental shifts take unrelated developmental paths | Derived traits involve developmental genes, but without separatrix convergence | Explains local $\mathbf{G}$-matrix alignment; no discrete fold/speciation claim | $\mathbf{s}\_G \thinspace \Delta\lambda\_G \approx \mathbf{s}\_E \thinspace \Delta\lambda\_E$ crosses the ancestral separatrix onto the same discrete attractor $P\_2$ |
| **Route Prediction & Speciation Tempo** | Predicted by $N\_e$, mutation supply, and selection alone (no $\mathcal{A}\_D$ effect) | Retrospective narrative fitted after observing radiation outcomes | Predicts short-to-intermediate trait trajectory ($\mathbf{G}\boldsymbol{\beta}$), not speciation route | Pre-registered $\mathcal{A}\_D$ predicts PLE vs. polygenic/*de novo* route, Bogert stasis ($\gamma\_{\text{coup}} \approx 0$), and barrier coupling |

---

## References

*(Entries tagged `[Step 6 verification]` mark citations drawn from recent 2020–2026 synthesis whose full titles, author lists, or bibliographic details should be verified against primary publisher PDFs prior to external submission.)*

* Alberch, P. (1982, 1991). Developmental constraints and nonlinear genotype-to-phenotype mapping. `[Step 6 verification: confirm exact journal titles, volumes, and pages]`
* Bogert, C. M. (1949). Thermoregulation in reptiles, a factor in evolution. *Evolution*, 3(3), 195–211.
* Chevin, L.-M., Lande, R., & Mace, G. M. (2010). Adaptation, plasticity, and extinction in a changing environment. `[Step 6 verification: confirm exact journal, volume, and pages]`
* Davidson, E. H., & Erwin, D. H. (2006). Gene regulatory networks and the evolution of animal body plans. *Science*, 311(5762), 796–800.
* Draghi, J. A., & Whitlock, M. C. (2012). Phenotypic plasticity facilitates mutational variance, genetic variance, and evolvability along the major axis of environmental variation. `[Step 6 verification: confirm exact journal, volume, and pages]`
* Frankel, N., Davis, G. K., Vargas, D., Wang, S., Payre, F., & Stern, D. L. (2010). Phenotypic robustness conferred by apparently redundant transcriptional enhancers. *Nature*, 466(7305), 490–493.
* Gallo, et al. (2024). *Cell Systems*, 15(9), 790–807. doi:`10.1016/j.cels.2024.08.001` `[Step 6 verification: add full author list and article title]`
* Ghosh, et al. (2026). Low-rank factorization of fitness across environments in *Saccharomyces*. `[Step 6 verification: add full author list, title, journal, volume, pages/DOI]`
* González-Forero, M. (2023; 2026 bioRxiv preprint). Evo-devo dynamics and multilocus sexual extension. `[Step 6 verification: add full titles, journals/DOIs, and publication status]`
* Kinsler, et al. (2020). Low-dimensional G–P–F factorization / limiting functions. `[Step 6 verification: add full author list, title, journal, volume, pages/DOI]`
* Kirschner, M. W., & Gerhart, J. C. (2005). *The Plausibility of Life: Resolving Darwin's Dilemma*. Yale University Press. `[Step 6 verification: confirm edition/pages]`
* Levis, N. A., & Pfennig, D. W. (2016). Evaluating 'plasticity-first' evolution in nature: key criteria and empirical approaches. `[Step 6 verification: confirm exact journal, volume, and pages]`
* Lupiáñez, D. G., et al. (2015). Disruptions of topological chromatin domains cause pathogenic re-wiring of gene-enhancer interactions. *Cell*, 161(5), 1012–1025.
* Manrubia, S., et al. (2021). Structural and biophysical genotype–phenotype maps. `[Step 6 verification: add full author list, title, journal, volume, and pages]`
* Milocco, L. (2026). *Evolutionary Journal of the Linnean Society*, 5(1), kzag023. doi:`10.1093/evolinnean/kzag023` `[Step 6 verification: add article title]`
* Milocco, L., & Uller, T. (2024). *Proceedings of the National Academy of Sciences*. doi:`10.1073/pnas.2320413121` `[Step 6 verification: add article title, volume, and page/article number]`
* Milocco, L., & Uller, T. (2026). *Proceedings of the National Academy of Sciences*. doi:`10.1073/pnas.2529820123` `[Step 6 verification: add article title, volume, and page/article number]`
* Ng, E. T., & Kinjo, A. R. (2023). Plasticity-led evolution in dynamical gene regulatory networks. `[Step 6 verification: confirm exact title, journal, volume, pages/DOI]`
* Petti, et al. (2023). Sparse low-rank matrix factorization of mutant fitness. `[Step 6 verification: add full author list, title, journal, volume, pages/DOI]`
* Rice, S. H. (2002). A general population genetic theory for the evolution of developmental interactions. `[Step 6 verification: confirm exact journal, volume, and pages]`
* Rutherford, S. L., & Lindquist, S. (1998). Hsp90 as a capacitor for morphological evolution. *Nature*, 396(6709), 336–342.
* Waddington, C. H. (1942, 1953). Canalization of development and genetic assimilation of acquired characters. `[Step 6 verification: confirm exact titles, journals, volumes, and pages]`
* Wagner, G. P., & Altenberg, L. (1996). Perspective: complex adaptations and the evolution of evolvability. `[Step 6 verification: confirm exact journal, volume, and pages]`
* West-Eberhard, M. J. (2003). *Developmental Plasticity and Evolution*. Oxford University Press.
* Wimsatt, W. C. (1986). Developmental constraints, generative entrenchment, and the innate-acquired distinction. In *Integrating Scientific Disciplines* (pp. 185–208). Martinus Nijhoff.
