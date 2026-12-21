---
title: Master Planning Document — Beyond Beanbag Gradualism
---

[← Back to Home](./index.md) · [Repository Overview](./README.md) · [Draft Manuscript](./beyond_beanbag_gradualism_draft_manuscript.md)

# Master Planning Document: Beyond Beanbag Gradualism

**Discipline:** History and Philosophy of Biology (HPS) and Theoretical Evolutionary Developmental Biology  
**Target Venues (Track 1 / Future Sequels):** *Journal of the History of Biology* · *Studies in History and Philosophy of Biological and Biomedical Sciences* · *Biological Theory*  
**Status:** Post-Audit Reset (Track 1 Active Priority · Track 2 v1 Frozen as Audited Pilot · Solo v2 Paused Pending Specialist Review)

---

## Provenance and Verification Boundary

To maintain scientific honesty outside traditional peer review, authorship and verification status are separated explicitly by track:

* **Track 1 — Core HPS Thesis, Refutations, and Project Direction (*Human-led, AI-assisted*):** Conceptual direction, framing, editorial decisions, and scope boundaries are human-led. Literature synthesis and prose were drafted and revised iteratively with AI assistance; primary-source citation and figure verification remain active in **Step 6**.
* **Track 2 — Dynamical ODE Simulation and Formal Analysis (*AI-led, human-assisted*):** The mathematical formulation, RK4 solver, and diagnostic metrics were proposed and executed by AI. The human author does not independently certify the numerical correctness or biological realism of the simulation. Following an external AI technical audit (`review.txt`), **v1 is frozen transparently as an illustrative pilot** for independent specialist inspection rather than expanded solo.

---

## 1. Strategic Repositioning and Current Assessment

Two external reviews—an initial scientific validation review and a subsequent mathematical/code audit of the Track 2 ODE (`review.txt`)—refined the project around a clear division of labor and an honest assessment of what is working versus what has reached a solo limit:

1. **What Works (Track 1 — Core HPS Critique and Science Translation):**
   * **Primary Claim:** Introductory biology textbooks and popular evolutionary narratives remain disproportionately anchored in mid-twentieth-century Modern Synthesis idealizations (1930s–1970s)—often termed "beanbag genetics"—which bracketed embryology and cellular organization for mathematical tractability. Contemporary evolutionary biology (Evo-Devo, regulatory genomics, and Plasticity-Led Evolution) already operates with richer, reciprocal causation.
   * **Working Hypothesis:** Across deep time, life repeatedly stabilized an underlying foundation and layered a decoupling regulatory mechanism on top of it—originally resolving immediate survival or structural bottlenecks, then supplying reusable toolkits across **nested branches of the tree of life** (*life built the tools first, multiple times*).
   * **Independent Convergence as Validity:** Discovering that key architectural intuitions already appear in advanced 2020s biology (especially core–periphery G–P map theory) validates the conceptual direction rather than undermining Track 1—turning the project's strongest differentiator into an **accessible science-translation bridge** connecting textbook pedagogy to active 2024–2026 theory.
2. **What Reached a Limit (Track 2 — Custom Formal Math and Solo ODE Expansion):**
   * **Extant Math Already Covers the Shorthand:** Writing $P = \mathcal{D}[f(G, E)]$ is mathematically equivalent to the general umbrella schema $P = \Phi(G, E)$ unless strict structural restrictions are imposed—and even then, theoretical biology already deploys mature dynamical frameworks, including tensor expansions (Rice, 2002), structural/neutral-network G–P maps, GRN alignment models, Evo-Devo Dynamics, and **2024–2026 core–periphery two-step decompositions** (Gallo et al., 2024; Milocco & Uller, 2024, 2026; Milocco, 2026).
   * **Verification Bottleneck (Beyond Timeouts):** Research-environment timeouts slowed iteration, but the deeper constraint is **independent verification**: the AI audit of `core_periphery_grn_ode.py` caught subtle algebraic and wiring errors that looked plausible on a casual read (detailed in Section 6.D). Without direct human mathematical verification or a computational collaborator, running solo AI-led ODE expansions raises error risk faster than insight.
   * **Honest Scope ("Niche Finding" as Rigor):** Narrowing the remaining open claim to a tight, falsifiable seam in active literature is not a setback—it is the difference between a dismissible manifesto and a question a specialist can actually evaluate.

### Strategic Avenue Comparison

| Avenue | Core Value / Originality | Solo Verification Risk | Remaining Effort | Current Decision |
| :--- | :--- | :--- | :--- | :--- |
| **1. Finish & Open Up Track 1 (HPS + Visual/Interactive Layer)** | High — bridges mid-century textbook myths and modern Evo-Devo for mixed open-internet readers. | Low — citations and figures check directly against primary papers. | Moderate (Step 6 audit, cleanup queue, Step 7 visuals). | **Active Priority #1** |
| **2. Science-Translation Bridge on 2020s Core–Periphery Evo-Devo** | High — few accessible syntheses translate 2024–2026 $\boldsymbol{\lambda}$-parameter & two-step decomposition papers alongside *Hox* scaffolding. | Low–moderate — faithfully explaining published papers rather than proving new theorems. | Moderate (sync `architectural_propensity_in_ple.md` & plain-language explainer). | **Active Priority #2** |
| **3. Track 2 Formal Math / `core_periphery_grn_ode_v2.py` & Route Theorem** | Potentially novel in narrow seams (Priority 5, barrier coupling, route prediction). | **High** — requires verifying dynamical systems, bifurcation analysis, and overlap with Milocco (2026). | High (rebuilt simulations, pop-gen coupling, pilot clade data). | **Freeze v1; pause solo; pitch 2-page ask to specialist** |
| **4. New Standalone Essays (Behavioral Drive & "Blueprint" Historiography)** | Moderate–high — natural HPS extensions of the layered-architecture thesis. | Low — qualitative HPS and literature synthesis. | Moderate per essay. | **Parked sequel queue (after Track 1 ships)** |

---

## 2. Preserving the "Architecture-First" Core Insight Rigorously

* **What "Architecture First" Means:** Organisms do not confront ecological challenges as unstructured collections of independent genes waiting for rare, coordinated *de novo* coding mutations. Selection for immediate cellular and developmental reliability repeatedly produced retained, nested regulatory architectures—from DNA–RNA–protein decoupling and endosymbiotic compartmentalization to cis-regulatory networks, chromatin domains, and conserved embryonic kernels.
* **Nested Branching, Not a Universal Ladder:** The thesis does **not** claim every lineage climbs uniformly toward higher complexity. Bacteria and archaea remain ecologically dominant without chromatin-insulated body plans, and lineages routinely simplify, lose, or repurpose regulatory layers.
* **Reciprocal Causation (Development and Selection as Partners):** Developmental regulatory architecture shapes the *generation, correlation, and viability* of phenotypic variation; natural selection causally shifts allele and trait distributions across generations to *filter viability first* and *stabilize adaptive states second*.
* **Explicit Boundary Conditions:** Plasticity-led, architecture-first divergence is a conditional evolutionary route, not a universal law. When plasticity maintains homeostasis inside an existing niche without exposing alleles to new selective regimes, it frequently **shields** the genome and **slows** genetic divergence (the **Bogert effect**).

---

## 3. Scientific Validation Audit & Remediation Matrix (Track 1)

| Review Finding | Why It Matters | Mandatory Remediation Across Repository |
| :--- | :--- | :--- |
| **1. Finch waiting-time calculation (Durrett–Schmidt)** | Durrett & Schmidt (2008) modeled waiting times for two coordinated *de novo* point mutations without standing variation, recombination, or introgression. Whole-genome studies show Darwin's finches used ancient standing haplotypes (*ALX1*, *HMGA2*) and introgression. | Restrict Durrett–Schmidt strictly to **David Lack's 1947 naive *de novo* gradualism** inside `refutations/finches_beaks.md`. Present modern genomics (Lamichhaney et al.; Grant & Grant) and craniofacial/song plasticity (*BMP4*, *Calmodulin*). |
| **2. "Waiting-time crisis" straw man** | Contemporary evolutionary theory already integrates standing variation, cis-regulatory evolution, polygenic adaptation, introgression, and plasticity. | Target **mid-century textbook pedagogy and early Modern Synthesis idealizations**, acknowledging modern population-genetic mechanisms upfront. |
| **3. Selection treated as passive "bookkeeping"** | Natural selection causally changes allele and phenotype distributions across generations. | Remove "bookkeeping" dismissals. Frame developmental architecture as structuring *available variation* and selection as causally *filtering and stabilizing* population frequencies (`refutations/fitness_and_the_two_halves_myth.md`). |
| **4. "Architecture first" as a universal law** | Plasticity can be neutral, maladaptive, or stabilizing rather than diversifying. | Frame architecture-first / PLE as a **conditional evolutionary mode** bounded by the **Bogert effect**. |
| **5. Non-coding DNA false binary** | Eukaryotic non-coding DNA contains regulatory elements, structural scaffolding, *and* genuinely neutral repetitive/transposon drift. | Replace "100% functional vs. 100% junk" with a three-part taxonomy separating active cis-regulatory architecture, architecture-dependent buffers, and neutral drift under Lynch's Mutational Hazard Hypothesis (`refutations/junk_dna_accumulation_reductio.md`). |
| **6. Taxonomic & mechanistic precision ("~35 body plans" & antibiotics)** | Phylum counts depend on taxonomic convention; antibiotic resistance, tolerance, persistence, HGT, and stress-induced mutagenesis are distinct phenomena. | Note that "~35 animal phyla" is a **taxonomic convention**. Separate **heritable genetic resistance**, **phenotypic tolerance**, **dormant persisters** (*hipBA*), and **stress-induced mutagenesis** (SOS/RpoS) in `refutations/antibiotic_resistance_myth.md`. |
| **7. Overstated supporting claims (Epigenetics, *Hsp90*, Neural Crest, Energetics)** | Epigenetic inheritance varies sharply by taxon; *Hsp90* releases mostly neutral/deleterious variation; neural crest domestication and mitochondrial energy thresholds remain debated. | Add taxon boundaries (plants/*C. elegans* vs. mammalian two-wave erasure), *Hsp90* selective-filtering caveat, Lane & Martin (2010) vs. Lynch & Marinov (2015), and debated status of Wilkins et al. (2014). |
| **8. Monotonic rise in macroevolutionary evolvability** | Diversification varies widely across clades and eras, and fossil curves reflect sampling biases. | Drop monotonic acceleration claims. Frame Benton's post-extinction curves as **competitive release interacting with clade-specific key innovations**, noting clade variation and sampling biases (e.g., Pull of the Recent). |
| **9. Software metaphors** | Terms like "operating system," "RAM/ROM," "write-back," "quality gate," and "regulatory intelligence" obscure measurable mechanisms. | Replace with biological terminology (*gene regulatory network architecture*, *genetic accommodation*, *internal developmental viability selection*, *regulatory buffering*). |

---

## 4. Revised Master Abstract (HPS & Nested Tree-of-Life Framing)

> Introductory biology textbooks frequently portray adaptive evolution as an externalist sequence in which isolated traits change piecemeal under environmental pressure. As a work of history and philosophy of biology, this manuscript argues that this pedagogical caricature preserves a mid-twentieth-century artifact of the early Modern Synthesis—which bracketed cellular architecture and embryology for mathematical tractability—rather than contemporary evolutionary research. Modern biology already incorporates standing variation, polygenic adaptation, cis-regulatory evolution, introgression, and developmental plasticity. As a working hypothesis and synthesis, this paper examines a recurring empirical pattern: the mechanisms enabling rapid adaptation consistently prove older, sturdier, and more reusable than the divergence events they drive. Across deep time, life repeatedly resolved immediate biochemical, structural, or developmental bottlenecks by retaining reliable foundations and layering decoupling mechanisms on top—from RNA-based peptide synthesis and archival DNA, to dynamic cellular scaffolding and organelles, to non-coding regulatory architecture (balanced against neutral drift), conserved *Hox* coordinate systems, and clade-specific life-cycle or physiological controls. Mapped onto nested branches of the tree of life, these sequential layers helped lineages expand into and subdivide ecological space while natural selection causally filtered viability and stabilized adaptive states—with boundary conditions such as the Bogert effect—and point specialists toward narrower, formally testable open seams inside modern core–periphery G–P map theory.

---

## 5. Section-by-Section Blueprint (`beyond_beanbag_gradualism_draft_manuscript.md`)

Anchored to **Core Thesis and Six-Chapter Roadmap**, following **Strata 1–5** in Chapter 2 and **Strata 6–7** in Chapter 3 to match `evidence/repeating_strata_of_plasticity.md` exactly:

* **Chapter 1 — The Causal Illusion:** Contrasts mid-century textbook pedagogy (beanbag genetics, strict allopatry, Lack 1947, early "junk DNA" dismissals) against modern evolutionary theory and frames the puzzles around adaptive mechanisms that consistently predate the divergences they drive.
* **Chapter 2 — The Architecture of Reliability (*Strata 1–5*):** Climbs through the root of cellular life, pre-eukaryotic (*Asgard*-grade) cells, and the eukaryotic branch:
  1. *Informational Decoupling:* Catalytic RNA $\to$ ribosomal peptides $\to$ archival double-stranded DNA (Eigen's error threshold).
  2. *Dynamic Cellular Architecture:* Dynamic membranes, actin/tubulin cytoskeletons, and ESCRT remodeling (*Asgard* grade).
  3. *Bioenergetic and Nuclear Compartmentalization:* Mitochondria/plastids and nuclear envelope (Lane & Martin 2010 alongside Lynch & Marinov 2015).
  4. *Non-Coding Regulatory Architecture:* Enhancers, shadow enhancers, splicing, and TADs balanced against neutral sequence drift (Lynch 2007) and *Allium* polyploidy.
  5. *Epigenetic Buffering and Capacitance:* DNA methylation, histone marks, small RNAs, and *Hsp90*—with taxon boundaries for mammalian two-wave erasure and selective-filtering caveats.
* **Chapter 3 — Internal Developmental Filtering and Phenotypic Modularity (*Strata 6–7*):** Extends the nested branching sequence into metazoans/bilaterians (Stratum 6 base) and derived clades such as Holometabola and Vertebrata (Stratum 6 derived and Stratum 7), replacing "Two-Stage Quality Gate" with **internal viability selection** followed by **external ecological selection** across spatial (*Hox*, Deep Homology, *BMP4*, *Calmodulin*), temporal (*Kr-h1* $\to$ *E93* metamorphosis), neuro-behavioral (neural crest hypothesis flagged as debated), and somatic/physiological axes (endothermy, V(D)J recombination). Clarifies that "~35 animal phyla" is a taxonomic convention.
* **Chapter 4 — Pioneering Niches Outward:** Frames plasticity-first / architecture-first divergence as a conditional route bounded by the **Bogert effect**. Integrates the modern Darwin's finches synthesis (`refutations/finches_beaks.md`), *Rhagoletis* and Janz & Nylin's Oscillation Hypothesis, and convergent *Anolis* ecomorph radiations.
* **Chapter 5 — Macroevolutionary Tempo and Diversification:** Interprets Benton's post-extinction vertebrate curves through **competitive release interacting with clade-specific key innovations**, noting clade heterogeneity and sampling biases (Pull of the Recent), alongside historical and comparative falsifiability tests.
* **Chapter 6 — Synthesis and Open Research Path:** Reconciles population genetics with developmental architecture in HPS terms. Treats $P = \mathcal{D}[f(G, E)]$ strictly as a **pedagogical contrast** against flat textbook cartoons and routes specialists directly to the core–periphery Track 2 framing in `evidence/architectural_propensity_in_ple.md` and the audited v1 pilot in `simulations/`.

---

## 6. Track 2: Core–Periphery G–P Map Positioning, $\mathcal{A}\_D$, and v1 Audit

### A. Situating the Project Inside Extant Theory (Correcting Earlier Overstatement)
* **Beyond $G + E + G \times E$:** Standard quantitative-genetic variance partitioning is only the introductory surface. Theoretical biology already models general G–P maps $P = \Phi(G, E)$ through multivariate tensor expansions (Rice, 2002), structural/neutral-network maps (Wagner & Altenberg, 1996; Manrubia et al., 2021), GRN plasticity/alignment simulations (Draghi & Whitlock, 2012; Ng & Kinjo, 2023), recursive Evo-Devo Dynamics (Alberch, 1991; González-Forero, 2023, 2026 preprint), empirical low-rank G–P–F factorization (Kinsler et al., 2020; Petti et al., 2023; Ghosh et al., 2026), and **core–periphery two-step decompositions** (Gallo et al., 2024; Milocco & Uller, 2024, 2026; Milocco, 2026).
* **Canonical PLE Prior Art:** Waddington (1942, 1953), West-Eberhard (2003), Kirschner & Gerhart (2005), and Levis & Pfennig (2016).
* **Upgraded Core–Periphery Notation:** Rather than defending $P = \mathcal{D}[f(G, E)]$ as a standalone law (which collapses onto $\Phi(G, E)$ unless constrained), Track 2 adopts the tighter subclass inside $\Phi(G, E)$ aligned with Gallo et al. (2024) and Milocco & Uller (2024, 2026):

$$
P = \mathcal{D}_{\text{core}}\!\bigl(\mathbf{x}_0,\, \boldsymbol{\lambda}_{\text{periph}}(G_{\text{periph}}, E, \epsilon)\bigr)
$$

  Here peripheral alleles ($G\_{\text{periph}}$), environmental cues ($E$), and developmental noise ($\epsilon$) shift origin-agnostic **developmental parameters** ($\boldsymbol{\lambda}\_{\text{periph}}$) and initial/boundary conditions ($\mathbf{x}\_0$), while the conserved core $\mathcal{D}\_{\text{core}}$ channels perturbations through its Jacobian $\mathbf{A}$—accounting for sensitivity-vector clustering **and** real outlier parameters (e.g., epithelial growth rate in tooth morphogenesis; pigmentation gene *BCO2*) across Milocco's (2026) three timescale coarse-grainings (*short-term quantitative genetics*, *adjacent possible*, and *global possible*).

### B. Three Open Seams and Priority 5 (Why Track 2 Remains Narrow but Honest)
Track 2 focuses strictly on what published core–periphery models do not yet resolve:
1. **Bifurcation Geometry to Speciation (Barrier Coupling):** Linking multistable folds and $\boldsymbol{\lambda}$-space input substitution to ecological/reproductive feedback ($\gamma\_{\text{repro}}$) to separate Bogert-effect stasis from rapid barrier coupling.
2. **Factorizability-Breakdown Diagnostics:** Measuring when core–periphery factorization fails under perturbation via paired effective dimensionality ($d\_{\text{eff}}$), sensitivity angle spread ($\bar{\theta}$), off-axis leak ratio ($\lVert \mathbf{r}\_{\perp} \rVert / \lVert \Delta\mathbf{x} \rVert$), and subspace overlap across $\mathrm{col}(J\_G\Phi)$, $\mathrm{col}(J\_E\Phi)$, and $\mathrm{col}(J\_{\epsilon}\Phi)$.
3. **Pre-Registered Route Prediction ($\mathcal{A}\_D$) and Priority 5:** Operationalizing *Architectural Accommodation Propensity* ($\mathcal{A}\_D = \alpha\_{\text{mod}} \cdot \beta\_{\text{buf}} \cdot \gamma\_{\text{repro}}$; **standardized from earlier $\Psi\_A$ and $\gamma\_{\text{coup}}$**) alongside the sharpest mathematical question surfaced by `review.txt` (**Priority 5**):

$$
\frac{\partial \mathbf{z}^*}{\partial \boldsymbol{\lambda}} = -J_{\text{core}}^{-1}\frac{\partial F}{\partial \boldsymbol{\lambda}}
$$

   > *Under what exact conditions does proximity to regulatory instability (one slow eigenmode of $J\_{\text{core}}$) simultaneously increase phenotypic response alignment **and** alter the strength and duration of selection for constitutive genetic accommodation?*

### C. Six-Test Empirical Protocol (Conceptual Prospectus)
Retained inside `evidence/architectural_propensity_in_ple.md` as the target empirical roadmap: (1) Pre-registered network topology and sensitivity-angle test; (2) Regulatory-buffer perturbation / knockout test; (3) Ancestral-state proxy reconstruction and input-substitution test; (4) Matched-route experimental evolution; (5) Comparative sister-clade modeling (HiSSE, $F\_{ST}$, $d\_{XY}$); and (6) Competing-model route inference across *de novo*, standing-variation, introgression, PLE, and neutral models. *Tractable systems:* threespine sticklebacks, *Spea* spadefoot toads, African rift-lake cichlids, *Rhagoletis* and nymphalid butterflies, *Saccharomyces* yeast, parallel plant ecotypes, and *Geospiza* finches.

### D. Track 2 v1 AI Audit Log and Freeze Policy (`simulations/`)
The independent AI audit (`review.txt`) of the v1 ODE prototype (`core_periphery_grn_ode.py`) verified core algebra and uncovered six concrete defects beyond our initial limitations list—triggering the decision to **freeze v1 honestly as an audited pilot** and pause solo development of `v2`:

| Audit Item | Exact Finding (`review.txt`, re-verified) | Action for v1 Freeze |
| :--- | :--- | :--- |
| **1. Exact linear dependence** | Because $(g\_{\text{bias}}, g\_{\text{rep}})$ add $(1, 0)$ and $(0, 1)$ directly to $(\dot{x}\_0, \dot{x}\_1)$, the chain rule forces $\mathbf{s}\_E = \mathbf{s}\_{g\_{\text{bias}}} - 0.35\mathbf{s}\_{g\_{\text{rep}}}$ and $\mathbf{s}\_{\epsilon} = 0.60\mathbf{s}\_{g\_{\text{bias}}} - 0.30\mathbf{s}\_{g\_{\text{rep}}}$. "8 perturbation directions" collapse to at most 6 independent pathways. | Relabel as **dependent perturbation directions**. |
| **2. `coop` mislabeling** | `coop` scales feedback amplitude ($a\_{\text{core}} = r\_{\text{core}} = 2.6\alpha\_{\text{buf}}(1 + 0.35 c\_{\text{coop}})$), while the Hill exponent stays fixed at $n = 4$. | Document as `feedback_amplitude_modifier` (not cooperativity). |
| **3. Unproven bifurcation & invalid separatrix** | Single-start sweep to $T = 14$ shows a *finite-time switch-like response*, not proven bistability or a saddle-node bifurcation. On $x\_0 = x\_1$ (baseline genetics), $\dot{x}\_0 - \dot{x}\_1 = -0.10 + 1.35\lambda\_E$ ($-0.10$ at $\lambda\_E = 0$), so it is not an invariant separatrix. | Downgrade to **finite-time switch-like response**; remove $x\_0 = x\_1$ separatrix claim. |
| **4. Linear feedforward block & wired outlier** | Downstream $(x\_2, x\_3, x\_4)$ is a purely feedforward linear block with strictly negative eigenvalues ($-0.564, -1.195, -1.241$ at $k = 1.0$; $-0.933, -1.010, -1.057$ at $k = 0.10$). `g_out` enters only $\dot{x}\_5$, guaranteeing sensitivity $(0, 0, 0, 1 - e^{-T})^\top$ by wiring. | Relabel as **structurally isolated outlier**. |
| **5. Hard-coded Bogert penalty** | Multiplying selection distance by $0.15$ multiplies the Gaussian exponent penalty by $0.15^2 = 0.0225$ (a **97.75% reduction**, widening effective $\sigma\_s$ from $0.90$ to $6.00$). Shielding is imposed exogenously, not generated endogenously. | Relabel as **exogenously attenuated-selection control**. |
| **6. Prior-art overlap (Milocco 2026)** | Milocco (2026) already couples a two-gene mutual-repression switch, low-dimensional accessibility, core–periphery separation, and simulated population evolution. | Cite explicitly; do not claim novelty for the mutual-repression core itself. |

**Drift and Symbol Collisions to Clear During v1 Freeze:**
* **Rationale vs. reviewed script drift:** Sync `simulations/core_periphery_grn_ode.md` to exact script values—**70 generations** (cue off 0–9, on 10–44, off 45–69; 35 on) instead of 65 gens (30 on); `sel_sd = 0.90` and Bogert `0.15×` (`0.0225` penalty factor) instead of `0.85` / `0.20×` (`0.04`); note classification metric (*fraction closer to $P\_2$ than $P\_1$*) vs. mean Euclidean error $\lVert P - P\_2 \rVert$; standardize underscore filename `core_periphery_grn_ode.py` (replacing hyphenated `core-periphery_grn_ode.py`).
* **Symbol collision fix:** Rename `k_coup` $\to$ `k_tissue` (downstream lateral tissue coupling) and $\gamma\_{\text{coup}}$ $\to$ $\gamma\_{\text{repro}}$ (ecological–reproductive coupling inside $\mathcal{A}\_D$).
* **Legacy toy demo:** Keep `operator_d_knockout.py`/`.md` renamed explicitly to `toy_linear_operator_benchmark.py`/`.md` (hand-coded non-emergent baseline).
* **Pause rule on `v2`:** Do **not** build `core_periphery_grn_ode_v2.py` solo. Reopen ODE work only with a specialist reviewer or collaborator who can verify equilibria, Jacobian eigenvalues, hysteresis sweeps, true stable manifolds, and an unconfounded $2 \times 2$ evolutionary design (no exogenous Bogert penalty).

---

## 7. Repository Synchronization & Execution Checklist

### Completed Baseline (Steps 0–5)
- [x] **Step 0 — Master Planning Document:** Created and synced HPS repositioning, validation matrix, Strata 1–7, `finches_beaks.md`, and reset roadmap.
- [x] **Step 1 — Standalone Refutations Remediation:** Updated `refutations/finches_beaks.md`, `junk_dna_accumulation_reductio.md`, `antibiotic_resistance_myth.md`, and `fitness_and_the_two_halves_myth.md`.
- [x] **Step 2 — Supporting Evidence Remediation:** Aligned `evidence/repeating_strata_of_plasticity.md` to Strata 1–7 with heuristic framing, neutral-drift balance, and taxon caveats.
- [x] **Step 3 — Main Manuscript Rewrite:** Rewrote `beyond_beanbag_gradualism_draft_manuscript.md` across Chapters 1–6 anchored to nested branching decoupling layers.
- [x] **Step 4 — Track 2 Note & v1 Pilot Drafts:** Rewrote `evidence/architectural_propensity_in_ple.md` onto 2024–2026 core–periphery framing (patched `\mathrm{col}` fix in Section 6); drafted v1 ODE pilot and separated toy benchmark.
- [x] **Step 5 — Landing Pages & Reset Sync:** Synced `history_of_biology_paper_planning_document.md` and `README.md` with Provenance Block, post-audit reset, v1 freeze policy, and symbol standardization (`k_tissue`, $\gamma\_{\text{repro}}$).

### Active Priority Queue (Track 1 Ship + Track 2 Honest Freeze)
- [ ] **Freeze Track 2 v1 Cleanly (Docs Only):**
  - [ ] Confirm file renames in repo: `operator_d_knockout.*` $\to$ `toy_linear_operator_benchmark.*`, unify `core_periphery_grn_ode.py` (underscore), and commit `review.txt` + `assets/images/track2_synthesis_simulation.png` (if not yet pushed).
  - [ ] Update `simulations/core_periphery_grn_ode.md` to exact script parameters (`70 gens`, `0.90`, `0.15×`), downgraded terminology table, "v1 AI Audit Summary" linking to `review.txt`, and `k_tissue` / $\gamma\_{\text{repro}}$ notation.
  - [ ] Sync `index.md` and `evidence/architectural_propensity_in_ple.md` descriptions (`\gamma_{\text{coup}} \to \gamma_{\text{repro}}`, link to frozen v1 pilot + `toy_linear_operator_benchmark.*`, plain-language core–periphery bridge note).
- [ ] **Step 6 — Primary-Source & Bibliography Verification Pass (Priority #1 for Credibility):**
  - [ ] Verify all flagged citations and DOIs in Section 8.2 against primary publisher pages and PDFs, plus exact quoted figures (mutation rates, Rubin et al. haplotype count, geological dates, fold-changes).
- [ ] **Minor Hygiene & Content Cleanup Queue:**
  - [ ] Add spatial-patchiness migration–selection limits (keeping aposematism parked or folding both) in `refutations/fitness_and_the_two_halves_myth.md`.
  - [ ] Grep entire repo for stale `darwins_finches_myth.md`, `Psi_A`, `operator_d_knockout`, `gamma_coup`, `k_coup`, and `core-periphery_grn_ode` references.
  - [ ] Audit live GitHub Pages MathJax rendering (`https://paljakka-bio.github.io/evolution-thesis/`): no `\operatorname`, no raw `&` inside math spans, clean inline subscripts under kramdown.
- [ ] **Step 7 — Visual & Interactive Layer (After Facts Lock):**
  - [ ] **Tier A (Static Visual Plates):** Nested tree-of-life 7-stratum map, sequential viability-to-ecological selection diagram, $P = \mathcal{D}[f(G, E)]$ pedagogical funnel vs. flat scatter, and concise visual slide deck.
  - [ ] **Tier B (Optional Flagship):** Standalone `explorable.html` pairing the accessible Track 1 prose with lightweight illustrative controls (explicitly labeled pedagogical / non-certified if embedding ODE playbacks).

### Outreach, Paused Work & Parked Sequels
- [ ] **Specialist Outreach (Two Tiny, Separate Asks):**
  - [ ] *Track 1 (HPS / Evo-Devo scholar or science writer):* Send 2-page summary + flagship essay + provenance note asking *"Is our characterization of 1930s–1970s pedagogy fair, and where do empirical claims slip past the evidence?"*
  - [ ] *Track 2 (G–P map / PLE theorist):* Send 2-page summary covering the narrow route-prediction / barrier-coupling / Priority 5 seam + frozen v1 audit asking *"Does this collapse onto existing work (e.g., Milocco 2026), or is this seam genuinely open?"*
- [ ] **Paused Solo — Step 8 (`core_periphery_grn_ode_v2.py`):** On hold unless a specialist confirms Priority 5 is open and collaborates on verification.
- [ ] **Parked Sequels (After Track 1 Ships):**
  - [ ] *Sequel Essay A:* Cultural inheritance and learned behavior (Allan Wilson's "behavioral drive" and culture-to-gene canalization).
  - [ ] *Sequel Essay B:* Historiography of textbook lag and the "blueprint" metaphor (why introductory texts stayed anchored to mid-century mutationism decades after Waddington, Margulis, and Kimura).

---

## 8. Core Bibliography

### 8.1 Core References
* Abzhanov, A., Protas, M., Grant, B. R., Grant, P. R., & Tabin, C. J. (2004). Bmp4 and morphological variation of beaks in Darwin's finches. *Science*, 305(5689), 1462–1465.
* Abzhanov, A., Kuo, W. P., Hartmann, C., Grant, B. R., Grant, P. R., & Tabin, C. J. (2006). The calmodulin pathway and evolution of elongated beak morphology in Darwin's finches. *Nature*, 442(7102), 563–567.
* Baym, M., Lieberman, T. D., Kelsic, E. D., Chait, R., Gross, R., Yelin, I., & Kishony, R. (2016). Spatiotemporal microbial evolution on antibiotic landscapes. *Science*, 353(6304), 1147–1151.
* Benton, M. J. (2014). *Vertebrate Palaeontology* (4th ed.). Wiley-Blackwell.
* Bogert, C. M. (1949). Thermoregulation in reptiles, a factor in evolution. *Evolution*, 3(3), 195–211.
* Carroll, S. B. (2005). *Endless Forms Most Beautiful: The New Science of Evo Devo*. W. W. Norton.
* Davidson, E. H., & Erwin, D. H. (2006). Gene regulatory networks and the evolution of animal body plans. *Science*, 311(5762), 796–800.
* Durrett, R., & Schmidt, D. (2008). Waiting for two mutations: With applications to regulatory sequence evolution and the limits of Darwinian evolution. *Genetics*, 180(3), 1501–1509.
* Frankel, N., Davis, G. K., Vargas, D., Wang, S., Payre, F., & Stern, D. L. (2010). Phenotypic robustness conferred by apparently redundant transcriptional enhancers. *Nature*, 466(7305), 490–493.
* Grant, P. R., & Grant, B. R. (2014). *40 Years of Evolution: Darwin's Finches on Daphne Major Island*. Princeton University Press.
* Haldane, J. B. S. (1957). The cost of natural selection. *Journal of Genetics*, 55(3), 511–524.
* Hutchison, C. A., et al. (2016). Design and synthesis of a minimal bacterial genome. *Science*, 351(6280), aad6253.
* Janz, N., & Nylin, S. (2008). The oscillation hypothesis of host-plant range and speciation. In *Specialization, Speciation, and Radiation* (pp. 203–215). University of California Press.
* Kirschner, M. W., & Gerhart, J. C. (2005). *The Plausibility of Life: Resolving Darwin's Dilemma*. Yale University Press.
* Lack, D. (1947). *Darwin's Finches*. Cambridge University Press.
* Lamichhaney, S., Berglund, J., Almén, M. S., Maqbool, K., Grabherr, M., Martinez-Barrio, A., ... & Andersson, L. (2015). Evolution of Darwin's finches and their beaks revealed by genome sequencing. *Nature*, 518(7539), 371–375.
* Lane, N., & Martin, W. (2010). The energetics of genome complexity. *Nature*, 467(7318), 929–934.
* Levis, N. A., & Pfennig, D. W. (2016). Evaluating 'plasticity-first' evolution in nature: Key criteria and empirical approaches. *Trends in Ecology & Evolution*, 31(7), 563–574.
* Losos, J. B. (2009). *Lizards in an Evolutionary Tree: Ecology and Adaptive Radiation of Anoles*. University of California Press.
* Lupiáñez, D. G., et al. (2015). Disruptions of topological chromatin domains cause pathogenic re-wiring of gene-enhancer interactions. *Cell*, 161(5), 1012–1025.
* Lynch, M. (2007). *The Origins of Genome Architecture*. Sinauer Associates.
* Lynch, M., & Marinov, G. K. (2015). The bioenergetic costs of a gene. *Proceedings of the National Academy of Sciences*, 112(51), 15690–15695.
* Mayr, E. (1963). *Animal Species and Evolution*. Harvard University Press.
* Mills, S. K., & Beatty, J. (1979). The propensity interpretation of fitness. *Philosophy of Science*, 46, 263–286.
* Ohno, S. (1972). So much "junk" DNA in our genome. *Brookhaven Symposia in Biology*, 23, 366–370.
* Osterwalder, M., et al. (2018). Enhancer redundancy provides phenotypic robustness in mammalian development. *Nature*, 554(7691), 239–243.
* Pelletier, J. F., et al. (2021). Genetic requirements for cell division in a genomically minimal cell. *Cell*, 184(9), 2430–2440.
* Rutherford, S. L., & Lindquist, S. (1998). Hsp90 as a capacitor for morphological evolution. *Nature*, 396(6709), 336–342.
* Sober, E. (1984). *The Nature of Selection: Evolutionary Theory in Philosophical Focus*. MIT Press.
* Waddington, C. H. (1953). Genetic assimilation of an acquired character. *Evolution*, 7(2), 118–126.
* West-Eberhard, M. J. (2003). *Developmental Plasticity and Evolution*. Oxford University Press.
* Wilkins, A. S., Wrangham, R. W., & Fitch, W. T. (2014). The "domestication syndrome" in mammals: A unified explanation based on neural crest cell behavior and genetics. *Genetics*, 197(3), 795–808.
* Wimsatt, W. C. (1986). Developmental constraints, generative entrenchment, and the innate-acquired distinction. In *Integrating Scientific Disciplines* (pp. 185–208). Martinus Nijhoff.

### 8.2 Citations Pending Primary-Source Verification (Step 6)
* **2024–2026 Core–Periphery & Two-Step G–P Map Literature** *(verify exact titles, authors, volumes, pages, and DOIs against publisher pages)*: Gallo et al. (2024, *Cell Systems* 15(9):790–807, DOI `10.1016/j.cels.2024.08.001`); Milocco & Uller (2024, *PNAS*, DOI `10.1073/pnas.2320413121`); Milocco & Uller (2026, *PNAS*, DOI `10.1073/pnas.2529820123`); Milocco (2026, *Evolutionary Journal of the Linnean Society* 5(1):kzag023, DOI `10.1093/evolinnean/kzag023`).
* **Broader G–P Map & Track 2 Prior-Art Citations:** Alberch (1991); Chevin, Lande & Mace (2010); Draghi & Whitlock (2012); Gardner et al. (2000); Ghosh et al. (2026); González-Forero (2023, 2026 preprint); Kinsler et al. (2020); Manrubia et al. (2021); Muñoz (2022); Ng & Kinjo (2023); Oster & Alberch (1982); Petti et al. (2023); Price et al. (2003); Rice (2002); Wagner & Altenberg (1996).
* **Antibiotic resistance (`refutations/antibiotic_resistance_myth.md`):** Balaban et al. (2019); D’Costa et al. (2011); Guerin et al. (2009); Levin-Reisman et al. (2017).
* **Finches (`refutations/finches_beaks.md`):** Rubin et al. (2022) (verify exact haplotype count and journal details).
* **Non-coding DNA (`refutations/junk_dna_accumulation_reductio.md`):** T. Ryan Gregory's "Onion Test" citation; Dan Graur et al.'s ENCODE critique; volume/page checks on 1951, 1980, 1990, 2004, and 2012 entries.
* **Fitness & selection (`refutations/fitness_and_the_two_halves_myth.md`):** Publishers for Darwin (1871) and Endler (1986); full initials/volume/pages for Merrill et al. (2012) and Nosil & Crespi (2006); Gould & Lewontin (1979).
* **Strata & HPS (`evidence/repeating_strata_of_plasticity.md` & main manuscript):** Margulis (1967); Eigen's error-threshold paper; Shubin, Tabin, & Carroll's Deep Homology paper; Ohno's 2R/WGD sources; *C. elegans* bacterial-avoidance TEI paper; Waddington (1942).
