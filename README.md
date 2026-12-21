# Evolution Beyond Beanbag Gradualism

### Why Life Radiates Outward Through Layered Regulatory Architecture

> **Core Thesis (History & Philosophy of Biology):** Introductory biology textbooks often portray evolution as a linear, externalist story in which random mutations create isolated traits and environmental pressure carves passive organisms into pre-existing niches. That caricature preserves mid-twentieth-century Modern Synthesis pedagogy rather than contemporary evolutionary biology. Across deep time, life repeatedly solved immediate physical, informational, and developmental bottlenecks by **retaining reliable foundations and stacking decoupling regulatory layers on top**—generating **structured phenotypic plasticity** that can expand ecological space first, while natural selection causally filters viability and stabilizes adaptive distributions afterward.

---

## Provenance & Verification Boundary

To keep authorship and review status transparent outside traditional academic publishing:

* **Track 1 — Core HPS Thesis, Refutations & Project Direction (*Human-led, AI-assisted*):** Conceptual direction, framing, scope boundaries, and editorial choices are human-led. Literature synthesis and prose were drafted and revised iteratively with AI assistance; primary-source citation and figure verification are underway in **Step 6**.
* **Track 2 — Formal G–P Map Note & ODE Pilot (*AI-led, human-assisted*):** The dynamical ODE prototype, RK4 solver, and diagnostic scripts were proposed and executed by AI. The human author does not independently certify the simulation's numerical correctness or biological realism. Following an external AI technical audit (`review.txt`), **Track 2 v1 is frozen as an audited pilot** for specialist inspection; solo mathematical expansion is paused.

---

## Two Tracks in This Repository

1. **Track 1 — History & Philosophy of Biology (HPS) Synthesis *(Active Priority)*:** Traces the pedagogical lag between mid-century "beanbag genetics" narratives and modern Evo-Devo, regulatory genomics, and population genetics, organized around a **working hypothesis** on nested, tree-of-life regulatory strata.
2. **Track 2 — Core–Periphery Plasticity-Led Evolution (PLE) Note *(Positioned & Frozen at v1)*:** While Track 1 occasionally contrasts $P = \mathcal{D}[f(G, E)]$ against flat textbook cartoons as a pedagogical visual, extant theoretical biology already generalizes beyond $G + E + G \times E$ to $P = \Phi(G, E)$ and mature dynamical frameworks. Track 2 situates this project directly inside **2024–2026 core–periphery / two-step decomposition** theory (Gallo et al., 2024; Milocco & Uller, 2024, 2026; Milocco, 2026):

$$
P = \mathcal{D}_{\text{core}}\!\bigl(\mathbf{x}_0,\, \boldsymbol{\lambda}_{\text{periph}}(G_{\text{periph}}, E, \epsilon)\bigr)
$$

   and narrows its open question to three testable seams—barrier coupling & Bogert-effect escape ($\gamma_{\text{repro}}$), factorizability-breakdown diagnostics, and pre-registered route prediction ($\mathcal{A}_D$)—alongside an audited v1 ODE pilot.

### Core Mechanisms

1. **Layering and Retention:** Biological complexity expands not by discarding reliable lower layers or inflating protein-coding gene counts, but by retaining ancient core machinery (from catalytic RNA and folded proteins to archival double-stranded DNA, dynamic cytoskeletons, organelles, and conserved axial patterning) and stacking decoupling control systems on top.
2. **Constraint as Reliability:** Deep developmental and genomic constraints—such as conserved embryonic patterning kernels, 3D chromatin insulation at specific loci, and taxon-bounded epigenetic reprogramming—limit disruptive pleiotropy and provide the stability within which modular variation operates.
3. **Conditional Plasticity-First Radiation:** Equipped with modular regulatory switches and behavioral flexibility, lineages can convert physical environments into newly occupied ecological niches before genetic accommodation stabilizes adaptive expression states—though plasticity is **not** a universal accelerator and can also shield alleles and slow divergence (the Bogert effect).

---

## Repository Guide & Reading Paths

### 1. Start Here (Accessible Overview)
* **[Overview & Reader Guide (`index.md`)](./index.md)** — A concise 1–2 page executive summary of the thesis, the three core principles, the anomalies left unresolved by mid-century textbook stories, and key boundary caveats.

### 2. Targeted Refutations & Pedagogical Critiques (`refutations/`)
* **[Darwin’s Finches and the "Niche-Sculpted Beak" Myth](./refutations/finches_beaks.md)** — Scopes waiting-time math strictly to David Lack's 1947 naive *de novo* gradualism, contrasting it with modern genomic findings (*ALX1* and *HMGA2* standing haplotypes, hybrid introgression), ancestral *BMP4* and *Calmodulin* craniofacial dials, and learned song imprinting.
* **[Antibiotic Resistance and the "Mutation-Filter" Myth](./refutations/antibiotic_resistance_myth.md)** — Separates heritable genetic resistance, phenotypic tolerance, persistence, and stress-induced mutagenesis/recombination, pairing ancient permafrost resistomes and SOS-regulated integrons with an accurate reading of laboratory stepwise-mutation experiments.
* **["Junk DNA" and the Passive Accumulation Myth](./refutations/junk_dna_accumulation_reductio.md)** — Replaces the false "100% rubbish vs. 100% functional" binary with a three-part taxonomy separating active regulatory architecture, architecture-dependent buffers, and neutral drift under Lynch's Mutational Hazard Hypothesis, illustrated by the *Allium* "Onion Test" and 2004–2021 deletion experiments.
* **[Refutation: *Evolution 101*'s "Evolutionary Fitness" and the Two-Halves Myth](./refutations/fitness_and_the_two_halves_myth.md)** — Restores natural selection's causal role while critiquing static beetle color tallying and the survival-vs.-mating split, featuring coupled ecological-reproductive traits (*Heliconius*, *Timema*), selection-rate math, and the inverted beetle plasticity diagram.

### 3. Deep-Time Evidence & Track 2 Pilot (`evidence/` & `simulations/`)
* **[The Repeating Strata of Plasticity in Nature](./evidence/repeating_strata_of_plasticity.md)** — Heuristic seven-stratum taxonomy aligned with Chapters 2–3, tracing molecular decoupling, non-coding regulatory architecture balanced against neutral drift, taxon-bounded epigenetic memory, *Hsp90* capacitance, Deep Homology, and sequential viability-to-ecological selection.
* **[Developmental Architecture as an Operator in Plasticity-Led Evolution](./evidence/architectural_propensity_in_ple.md)** — Translates 2024–2026 core–periphery and two-step decomposition theory ($\boldsymbol{\lambda}_{\text{periph}}$, core Jacobian $\mathbf{A}$, sensitivity-vector clustering, and outlier tradeoffs like *BCO2*) into $\mathcal{A}_D$, factorizability-breakdown diagnostics, and a six-test empirical protocol.
* **Frozen Track 2 v1 Simulation Artifacts (`simulations/`):**
  * **[Audited v1 ODE Pilot (`core_periphery_grn_ode.md`)](./simulations/core_periphery_grn_ode.md)** · **[Python Code (`core_periphery_grn_ode.py`)](./simulations/core_periphery_grn_ode.py)** — *AI-led, human-assisted pilot frozen with known audit findings* (linearly dependent perturbation directions, feedback-amplitude parameter mislabeled `coop`, finite-time switch rather than proven bifurcation, wired outlier, and exogenously attenuated Bogert control). Linked audit notes: [`review.txt`](./simulations/review.txt).
  * **[Illustrative Toy Baseline (`toy_linear_operator_benchmark.md`)](./simulations/toy_linear_operator_benchmark.md)** · **[Python Code (`toy_linear_operator_benchmark.py`)](./simulations/toy_linear_operator_benchmark.py)** — Original hand-coded low-rank matrix demo *(formerly `operator_d_knockout.*`)*, retained purely for version history and pedagogical contrast.

### 4. Full Manuscript & Planning Roadmap
* **[Beyond Beanbag Gradualism — Draft Manuscript](./beyond_beanbag_gradualism_draft_manuscript.md)** — The complete six-chapter HPS synthesis tracing how mid-century pedagogy bracketed development, mapping Strata 1–7 across nested branches of the tree of life, examining boundary conditions (Bogert effect, sampling biases), and linking out to Track 2.
* **[Paper Planning Document & Roadmap](./history_of_biology_paper_planning_document.md)** — Master blueprint, Provenance Block, post-audit reassessment of the four avenues, validation matrix, v1 ODE audit log, execution checklist, and Step 6 bibliography tracker.

---

## Project Status & Roadmap

* [x] **Step 0 — Master Planning & Validation Audit:** Repositioned around Track 1 (HPS) and Track 2 (PLE), incorporating the scientific validation remediation matrix.
* [x] **Step 1 — Standalone Refutations Remediation:** Updated `finches_beaks.md`, `antibiotic_resistance_myth.md`, `junk_dna_accumulation_reductio.md`, and `fitness_and_the_two_halves_myth.md`.
* [x] **Step 2 — Supporting Evidence Remediation:** Aligned `evidence/repeating_strata_of_plasticity.md` to Strata 1–7 with heuristic framing, neutral-drift balance, and taxon caveats.
* [x] **Step 3 — Main Manuscript Rewrite:** Rewrote `beyond_beanbag_gradualism_draft_manuscript.md` around six chapters anchored to nested branching decoupling layers on the tree of life.
* [x] **Step 4 — Track 2 Core–Periphery Note & v1 Pilot:** Rebuilt `evidence/architectural_propensity_in_ple.md` onto 2024–2026 core–periphery framing and drafted the v1 ODE pilot alongside the toy linear baseline.
* [x] **Step 5 — Post-Audit Reset & Roadmap Sync:** Updated `history_of_biology_paper_planning_document.md` and `README.md` with the Provenance Block, audited v1 freeze policy, and standardized notation (`k_tissue`, $\gamma_{\text{repro}}$).
* [ ] **Track 1 Cleanup & Track 2 v1 Freeze Sync:** Finalize `toy_linear_operator_benchmark.*` rename, unify `core_periphery_grn_ode.py` (underscore), align `core_periphery_grn_ode.md` to exact script parameters (`70 gens`, `0.90`, `0.15×`) + `review.txt` summary, sync `index.md` / `architectural_propensity_in_ple.md` ($\gamma_{\text{coup}} \to \gamma_{\text{repro}}$), add spatial-patchiness note to `fitness_and_the_two_halves_myth.md`, grep stale links, and verify MathJax rendering.
* [ ] **Step 6 — Primary-Source & Bibliography Verification Pass *(Active Priority #1)*:** Verify incomplete journal volumes, page numbers, publishers, 2024–2026 DOIs, and quoted empirical figures against primary papers.
* [ ] **Step 7 — Visual & Interactive Layer *(Active Priority #2)*:** Static SVG/PNG plates and visual slide deck (nested tree-of-life strata map, sequential viability-to-ecological selection, pedagogical funnel vs. scatter); optional `explorable.html`.
* [ ] **Specialist Outreach (Separate Short Asks):** Share a 2-page Track 1 HPS summary with an HPS/Evo-Devo reader and a 2-page Track 2 seam note (barrier coupling, route prediction, slow-eigenmode trade-off) with a G–P map / PLE specialist.
* [ ] **Step 8 — Track 2 v2 Simulation *(Paused Solo)*:** On hold pending independent mathematical review or collaboration.
* [ ] **Parked Sequels *(After Track 1 Ships)*:** Follow-up essays on (a) cultural inheritance / learned behavior (*behavioral drive*) and (b) historiography of textbook lag and the "blueprint" metaphor.

---

## Note on Workflow & License

This is a self-published, open-science exploratory project developed iteratively with AI assistance outside traditional peer-reviewed academic publishing (see **Provenance & Verification Boundary** above).

This work is licensed under the [**Creative Commons Attribution 4.0 International (CC BY 4.0)**](https://creativecommons.org/licenses/by/4.0/) license. You are free to share, quote, and adapt the material for any purpose, provided appropriate credit is given to the author.
