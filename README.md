# Evolution Beyond Beanbag Gradualism

### Why Life Radiates Outward Through Layered Regulatory Architecture

> **Core Thesis (History & Philosophy of Biology):** Introductory biology textbooks often portray evolution as a linear, externalist story in which random mutations create isolated traits and environmental pressure carves passive organisms into pre-existing niches. That caricature preserves mid-twentieth-century Modern Synthesis pedagogy rather than contemporary evolutionary biology. Across deep time, life repeatedly solved immediate physical, informational, and developmental bottlenecks by **retaining reliable foundations and stacking decoupling regulatory layers on top**—generating **structured phenotypic plasticity** that can expand ecological space first, while natural selection causally filters viability and stabilizes adaptive distributions afterward.

---

On AI use, Provenance & Verification Boundary:

Track 1 (Core HPS Thesis, Refutations & Project Direction): Human-led, AI-assisted. Conceptual direction, framing, editorial decisions, and scope boundaries are human-led; literature synthesis and prose were drafted and revised iteratively with AI assistance.

Track 2 (Dynamical ODE Simulation & Formal Analysis): AI-led, human-assisted. The mathematical formulation, RK4 solver, and diagnostic metrics were proposed and executed by AI. The human author does not independently certify the numerical correctness or biological realism of the simulation; the model specification below is written as a self-contained artifact for independent specialist verification.

---

## Two Tracks in This Repository

1. **Track 1 — History & Philosophy of Biology (HPS) Synthesis:** Traces the pedagogical lag between mid-century "beanbag genetics" narratives and modern Evo-Devo, regulatory genomics, and population genetics, organized around a **working hypothesis** on nested, tree-of-life regulatory strata.
2. **Track 2 — Testable Plasticity-Led Evolution (PLE) Hypothesis:** Compares three formulations of the genotype-to-phenotype map—outdated $P = f(G, E)$ as a causal theory, structurally under-specified $P = f(D, G, E)$, and a falsifiable operator hypothesis:

$$
P = \mathcal{D}[f(G, E)]
$$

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

### 3. Deep-Time Evidence & Track 2 Formal Model (`evidence/` & `simulations/`)
* **[The Repeating Strata of Plasticity in Nature](./evidence/repeating_strata_of_plasticity.md)** — Heuristic seven-stratum taxonomy aligned with Chapters 2–3, tracing molecular decoupling, non-coding regulatory architecture balanced against neutral drift, taxon-bounded epigenetic memory, *Hsp90* capacitance, Deep Homology, and sequential viability-to-ecological selection.
* **[Developmental Architecture as an Operator in Plasticity-Led Evolution](./evidence/architectural_propensity_in_ple.md)** — Formalizes the progression from $P = f(G, E)$ and $P = f(D, G, E)$ to $P = \mathcal{D}[f(G, E)]$, defines *Architectural Accommodation Propensity* ($\mathcal{A}_D$), and sets out a six-test empirical protocol and model discrimination matrix ([Simulation Rationale](./simulations/operator_d_knockout.md) · [Python Code](./simulations/operator_d_knockout.py)).

### 4. Full Manuscript & Planning Roadmap
* **[Beyond Beanbag Gradualism — Draft Manuscript](./beyond_beanbag_gradualism_draft_manuscript.md)** — The complete six-chapter HPS synthesis tracing how mid-century pedagogy bracketed development, mapping Strata 1–7 across nested branches of the tree of life, examining boundary conditions (Bogert effect, sampling biases), and linking out to the Track 2 operator hypothesis.
* **[Paper Planning Document & Roadmap](./history_of_biology_paper_planning_document.md)** — Master outline, scientific validation audit and remediation matrix, Track 2 PLE roadmap, execution checklist, and bibliography tracker.

---

## Project Status & Roadmap

* [x] **Step 0 — Master Planning & Validation Audit:** Repositioned around Track 1 (HPS) and Track 2 (PLE), incorporating the scientific validation remediation matrix.
* [x] **Step 1 — Standalone Refutations Remediation:** Updated `finches_beaks.md`, `antibiotic_resistance_myth.md`, `junk_dna_accumulation_reductio.md`, and `fitness_and_the_two_halves_myth.md` *(optional follow-up queued: spatial-patchiness and aposematism/warning-coloration subsections in `fitness_and_the_two_halves_myth.md`)*.
* [x] **Step 2 — Supporting Evidence Remediation:** Aligned `evidence/repeating_strata_of_plasticity.md` to Strata 1–7 with heuristic framing, neutral-drift balance, and taxon caveats.
* [x] **Step 3 — Main Manuscript Rewrite:** Rewrote `beyond_beanbag_gradualism_draft_manuscript.md` around six chapters anchored to nested branching decoupling layers on the tree of life.
* [x] **Step 4 — Track 2 Operator Extension & Toy Benchmark:** Drafted `evidence/architectural_propensity_in_ple.md` plus separated `simulations/operator_d_knockout.md` and `simulations/operator_d_knockout.py`.
* [x] **Step 5 — Repository Landing-Page & Roadmap Sync:** Aligned `index.md`, `README.md`, and `history_of_biology_paper_planning_document.md` (standardized paths and $\mathcal{A}_D$).
* [ ] **Step 6 — Primary-Source & Bibliography Verification Pass:** Verify incomplete journal volumes, page numbers, publishers, and quoted figures against primary literature.
* [ ] **Step 7 — Visual & Interactive Layer:** Slide deck and SVG/PNG diagrams covering the nested tree-of-life strata map, sequential viability-to-ecological selection, and $P = \mathcal{D}[f(G, E)]$.
* [ ] **Step 8 — Track 2 Mechanistic Simulation (Optional):** Upgrade from the illustrative matrix script to an evolving gene-regulatory-network benchmark comparing *de novo*, standing-variation, introgression, and plasticity-led routes.

---

## Note on Workflow & License

This is a self-published, open-science exploratory project developed iteratively with AI assistance outside traditional peer-reviewed academic publishing.

This work is licensed under the [**Creative Commons Attribution 4.0 International (CC BY 4.0)**](https://creativecommons.org/licenses/by/4.0/) license. You are free to share, quote, and adapt the material for any purpose, provided appropriate credit is given to the author.
