---
title: Refutation — "Evolutionary Fitness" and the Two-Halves Myth
---

[← Back to Home](../index.md) · [Full Manuscript](../beyond_beanbag_gradualism_draft_manuscript.md) · [Operator Extension (`P = D[f(G, E)]`)](../evidence/architectural_propensity_in_ple.md)

# Refutation: *Evolution 101*'s "Evolutionary Fitness" and the Two-Halves Myth

In UC Berkeley's *Evolution 101* module on [**Evolutionary fitness**](https://evolution.berkeley.edu/evolution-101/mechanisms-the-processes-of-evolution/evolutionary-fitness/), fitness is introduced through how successful a genotype is at leaving offspring in the next generation relative to other genotypes, illustrated alongside green and brown beetles and framed with the claim:

> *"We tend to think of natural selection acting on survival ability — but, as the concept of fitness shows, that’s only half the story. When natural selection acts on mate-finding and reproductive behavior, biologists call it sexual selection."*

As a first-pass teaching aid, that framing points to two real facts: reproductive success depends on mating as well as survival, and differential reproduction changes which genotypes dominate future generations. As a complete causal picture of how lineages diversify, however, it creates an **explanatory inversion**. Treating realized offspring counts and an isolated "survival vs. mating" split as the core story hides the developmental and behavioral architecture that generates viable phenotypic alternatives and couples ecology to reproduction.

![Inverting the Fitness Myth: Adaptability vs. Static Tallying](../assets/images/inverted_fitness_beetles.jpeg)

---

## 1. Realized Offspring Counts vs. Generative Architecture

In contemporary philosophy of biology and evolutionary theory, **natural selection is genuinely causal**: when heritable traits differ in their expected survival and reproductive success in a given environment, selection causally shifts allele and trait distributions across generations. To avoid conflating fitness with circular hindsight ("survivors survived"), philosophers such as **Mills and Beatty (1979)** formalized the **propensity interpretation of fitness**—defining fitness not merely as the realized headcount of offspring, but as an organism's *probabilistic capacity* to survive and reproduce in a given selective regime (see also Sober, 1984).

Where the introductory beetle-pedigree graphic falls short is not that selection fails to move populations, but that **it leaves the generative half of evolution completely offstage**. Diagramming "lower fitness" green beetles and "higher fitness" brown beetles tells us which variant increased in frequency under one static snapshot; it does not explain:

* How a genome builds coordinated morphological, physiological, and pigmentary states without fracturing embryonic viability,
* Why a lineage can deploy multiple adaptive states across shifting conditions rather than being trapped in a single fixed phenotype, or
* Why two lineages posting identical short-term offspring counts in a stable patch can diverge wildly in long-term persistence and speciation potential when environments change.

Under the operator framing explored in [`evidence/architectural_propensity_in_ple.md`](../evidence/architectural_propensity_in_ple.md) ($P = \mathcal{D}[f(G, E)]$), high long-term adaptability is rarely the victory of a single rigid color morph. It rests on an underlying **developmental regulatory architecture** that can express *both* brown and green states (or a broader palette of phenotypes) coherently across environments, with selection causally tuning and stabilizing which state predominates in each ecological context:

$$
\text{Developmental and Behavioral Architecture } (\mathcal{D}) \longrightarrow \text{Structured Variation and Niche Exposure} \longrightarrow \text{Causal Filtering and Stabilization by Selection}
$$

---

## 2. Why "Survival vs. Sexual Selection" Can Slice the Organism Along the Wrong Axis

When Charles Darwin introduced sexual selection in *The Descent of Man, and Selection in Relation to Sex* (1871), he was solving a specific puzzle: why ornate displays and weapons evolve even when they appear costly to survival. Separating **viability selection** (survival) from **sexual selection** (mating success) remains a valuable *analytical partition* in quantitative evolutionary studies, allowing researchers to measure how fitness components combine or pull in opposite directions.

The pedagogical error arises when that analytical ledger is mistaken for separate biological compartments—implying one set of traits governs survival and an unrelated "other half" governs mating. In many well-documented radiations, ecology, morphology, coloration, and reproductive isolation are **coupled directly** through shared developmental or behavioral links:

* ***Heliconius* Butterflies (Ecological Selection on a Mating Cue):** In Neotropical *Heliconius* species (such as *H. melpomene* and *H. cydno*), disruptive ecological selection acts directly on warning wing color patterns that deter predators—and those exact same wing patterns function as mate-recognition cues driving assortative mating and reproductive isolation (Merrill et al., 2012).
* ***Timema cristinae* Walking Sticks (Color, Host Plant, and Mating):** Populations feeding on distinct host plants (*Ceanothus* and *Adenostoma*) diverge simultaneously in cryptic color pattern, body shape, host-plant feeding preference, and mate preference, linking predator-driven camouflage directly to cryptic reproductive isolation (Nosil & Crespi, 2006).
* **Darwin's Finches (*Geospiza*):** Modular craniofacial signaling axes (*BMP4*, *Calmodulin*) and ancient standing haplotypes (*ALX1*, *HMGA2*) tie seed-crushing ecology to beak geometry, while socially learned song imprinting links ecology to mating boundaries (see [`refutations/darwins_finches_myth.md`](./darwins_finches_myth.md)).
* **Developmental Coupling Hypotheses:** Shared embryonic and neuroendocrine pathways routinely covary coloration, morphology, and stress or social behavior—for example, neural crest cell migration has been proposed as a unifying developmental link across domesticated traits (Wilkins, Wrangham, & Fitch, 2014), though the generality of that hypothesis remains actively debated.

Behavior, habitat choice, and mate recognition are therefore not passive add-ons sitting beside a separate "survival" column; they actively shape **which selective environments** a population experiences and whether ecological divergence translates into reproductive isolation (the key boundary condition for escaping the Bogert effect).

---

## 3. The Homogenization Calculation: What a Single Constant Filter Actually Predicts

*Evolution 101*'s companion green-versus-brown beetle illustration reduces adaptation to four steps: trait variation (green vs. brown), differential predation (birds eat green beetles more often), heredity, and the conclusion that *"if this process continues, eventually, all individuals in the population will be brown."*

Population genetics lets us compute exactly how rapidly that single-filter idealization strips diversity out of a locus. Suppose brown has relative fitness $1$ and green suffers a constant selective disadvantage $s \in (0, 1)$ (relative fitness $1 - s$), starting from an equal allele split ($p\_0 = 0.50$, $q\_0 = 0.50$) and driving the green allele down to $q\_T = 0.001$ ($p\_T = 0.999$).

In a direct (haploid/genic) model under discrete, non-overlapping generations and random mating, the allele ratio shifts by $(1 - s)$ every generation:

$$
\frac{q_t}{p_t} = \frac{q_0}{p_0}(1 - s)^t
$$

Solving for the number of generations $t$ required to reach $p\_T = 0.999$ ($q\_T / p\_T = 0.001 / 0.999 = 1/999$):

$$
t = \frac{\ln\!\left(\frac{q_T / p_T}{q_0 / p_0}\right)}{\ln(1 - s)} = \frac{\ln(1 / 999)}{\ln(1 - s)} \approx \frac{-6.907}{\ln(1 - s)}
$$

In a diploid model where green is **recessive** ($aa$ has fitness $1 - s$; $AA$ and $Aa$ appear brown with fitness $1$), heterozygotes shield rare green alleles from birds, slowing final clearance roughly as $t \approx 1 / (s \cdot q\_T)$:

| Selection Coefficient ($s$ against green) | Green Relative Fitness ($1 - s$) | Direct / Haploid Gens ($q: 0.50 \to 0.001$) | Diploid Recessive Allele Gens ($q: 0.50 \to 0.001$)* |
| :--- | :--- | :--- | :--- |
| $0.01$ (1% disadvantage) | $0.99$ | $\approx 687$ | $> 100,000$ |
| $0.05$ (5% disadvantage) | $0.95$ | $\approx 135$ | $\approx 20,092$ |
| $0.10$ (10% disadvantage) | $0.90$ | $\approx 66$ | $\approx 10,043$ |
| $0.25$ (25% disadvantage) | $0.75$ | $\approx 24$ | $\approx 4,014$ |
| $0.50$ (50% disadvantage) | $0.50$ | $\approx 10$ | $\approx 2,004$ |
| $0.80$ (80% disadvantage) | $0.20$ | $\approx 4.3$ | $\approx 1,250$ |

*\*Note: For a recessive allele $a$, $q\_0 = 0.50$ corresponds to 25% visible green homozygotes ($q\_0^2$), and $q\_T = 0.001$ corresponds to $10^{-6}$ visible green beetles. Visible green phenotypes drop far sooner than the shielded recessive allele vanishes.*

### Limits of "Spatial Patchiness" as a Catch-All Explanation

To explain why a constant selective filter does not erase one color morph altogether, introductory discussions routinely appeal to **spatial patchiness** (green leaves versus brown bark micro-niches), fluctuating environments, **frequency-dependent predation** (predators switching search images), and recessive masking. Those processes genuinely slow homogenization in population-genetic models, and they can maintain polymorphism—but treating spatial patchiness as a *strong explanation for species divergence* runs into three concrete limits:

1. **Noisy Backgrounds Lower $s$ Without Proving Strict Matching:** Real habitats are not clean sheets of uniform brown bark and flat green leaves. Even sharp-eyed predators face shadows, dappled light, twigs, moss, and fallen detritus that allow multiple coloration strategies—not solely direct substrate matching—to evade detection. While imperfect predation can still produce a weak statistical bias when averaged over large populations, attributing a beetle's color on bark to "patch adaptation" without measured predation and background-use data risks slipping into retrospective storytelling. As the table above illustrates, lowering $s$ from $0.50$ to $0.01$ stretches clearance from $\approx 10$ generations to $\approx 687$ (haploid) or $> 100,000$ (masked recessive).
2. **Migration–Selection Balance Demands Extreme Fidelity or Immobility:** For spatial patches to produce *divergent lineages* rather than a mixed polymorphism, local selection ($s$) must overpower mixing by dispersal ($m$), and individuals must disproportionately mate within their preferred patch. Where beetles move freely across overlapping micro-habitats without strict territoriality, gene flow blends coloration across patch boundaries. Sharp patch-based divergence arises mainly in unusually sedentary or host-faithful systems—such as *Rhagoletis* fruit flies mating directly on their host fruit, or wingless *Timema cristinae* walking sticks clinging to distinct shrub hosts—precisely because **habitat choice and reproductive isolation are behaviorally coupled** (the $\gamma\_{\text{coup}}$ condition in [`evidence/architectural_propensity_in_ple.md`](../evidence/architectural_propensity_in_ple.md)).

$$
\text{Gene Flow Swamping } (m \gg s) \;\longrightarrow\; \text{Blurred Polymorphism} \qquad\text{vs.}\qquad \text{Low } m \text{ and Host-Mate Coupling } \;\longrightarrow\; \text{Patch Divergence}
$$

3. **Combinatorial Ceiling of Visual Patches:** There are roughly 400,000 described species of beetles (Coleoptera) alone. Even combining substrate colors, shadows, and textures produces far too few distinct visual-camouflage niches to partition biodiversity on that scale. Real ecological radiation in insects relies on far richer dimensions—host-plant chemistry, fungal and microbial associations, chemical and acoustic signaling, and temporal decoupling via holometabolous metamorphosis—rather than simple substrate-color matching.

Recognizing both the genuine mechanisms of polymorphism maintenance and the narrow limits of visual patchiness sharpens the deeper question left offstage by the textbook beetle example: *keeping* two colors alive in a messy forest is one problem; *building* a developmental and behavioral architecture capable of expressing multiple viable morphologies across habitats—and coupling ecology to mating when radiation occurs—is another.

---

## 4. Putting Fitness in Proportion

A balanced History and Philosophy of Biology critique keeps both halves of the causal picture intact:

1. **What Fitness and Selection Explain:** Given heritable variation in survival or mating propensity, natural selection (and sexual selection) **causally shifts allele and trait frequencies** across generations—driving local adaptation, maintaining polymorphisms in patchy habitats, and stabilizing induced traits through genetic accommodation (West-Eberhard, 2003; Levis & Pfennig, 2016).
2. **What Developmental Architecture Explains:** Before selection can filter static morphs or sort standing alleles, **conserved regulatory architectures** determine *which* coordinated phenotypes are viable, *whether* survival and mating cues are coupled, and *how broad a reaction norm* a lineage can deploy across changing environments (Kirschner & Gerhart, 2005).

Measuring beetle offspring counts shows selection doing real demographic work—but mistaking a single-locus color sweep for the whole engine of biodiversity mistakes a downstream filter for the architecture that made the variation possible.

---

## References

* Darwin, C. (1871). *The Descent of Man, and Selection in Relation to Sex*.
* Endler, J. A. (1986). *Natural Selection in the Wild*.
* Kirschner, M. W., & Gerhart, J. C. (2005). *The Plausibility of Life: Resolving Darwin's Dilemma*. Yale University Press.
* Levis, N. A., & Pfennig, D. W. (2016). Evaluating 'plasticity-first' evolution in nature: Key criteria and empirical approaches. *Trends in Ecology & Evolution*, 31(7), 563–574.
* Merrill et al. (2012). Disruptive ecological selection on a mating cue. *Proceedings of the Royal Society B*, 279(1749), 4907–4913.
* Mills, S. K., & Beatty, J. (1979). The propensity interpretation of fitness. *Philosophy of Science*, 46, 263–286.
* Nosil, P., & Crespi, B. J. (2006). Ecological divergence promotes the evolution of cryptic reproductive isolation. *Proceedings of the Royal Society B*.
* Sober, E. (1984). *The Nature of Selection: Evolutionary Theory in Philosophical Focus*. MIT Press.
* West-Eberhard, M. J. (2003). *Developmental Plasticity and Evolution*. Oxford University Press.
* Wilkins, A. S., Wrangham, R. W., & Fitch, W. T. (2014). The "domestication syndrome" in mammals: A unified explanation based on neural crest cell behavior and genetics. *Genetics*, 197(3), 795–808.
