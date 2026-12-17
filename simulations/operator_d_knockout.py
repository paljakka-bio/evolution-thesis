```python
"""
operator_d_knockout.py

Numerical benchmark comparing:
  1. Flat "Beanbag" Genotype-to-Phenotype Map: P = f(G, E)  [D = I]
  2. Buffered Developmental Operator:          P = D_intact[f(G, E)]
  3. Architecture-Disablement Knockout:        P = D_knockout[f(G, E)]

See simulations/operator_d_knockout.md for mathematical rationale and interpretation.
"""

import numpy as np


def effective_rank(phenotypes: np.ndarray) -> float:
    """Compute effective dimensionality (participation ratio) of phenotypic covariance."""
    cov = np.cov(phenotypes, rowvar=False)
    eigvals = np.linalg.eigvalsh(cov)
    eigvals = eigvals[eigvals > 1e-12]
    return float((np.sum(eigvals) ** 2) / np.sum(eigvals ** 2))


def run_simulation(
    seed: int = 42,
    n_individuals: int = 5000,
    n_loci: int = 40,
    n_traits: int = 12,
) -> None:
    rng = np.random.default_rng(seed)

    # Raw high-dimensional input vector u = f(G, E) in R^N
    # Standing peripheral alleles G are isotropic; environment E_novel shifts axis 0.
    G = rng.normal(0.0, 0.35, size=(n_individuals, n_loci))
    E_ancestral = np.zeros((n_individuals, n_loci))
    E_novel = np.zeros((n_individuals, n_loci))
    E_novel[:, 0] = 1.6

    u_ancestral = G + E_ancestral
    u_novel = G + E_novel

    # Low-rank encoder W_encode (2 latent dials x 40 loci)
    # Loci 0..4 drive Dial 1; loci 5..9 drive Dial 2; loci 10..39 lie in ker(D).
    W_encode = np.zeros((2, n_loci))
    W_encode[0, :5] = np.array([1.0, 0.6, 0.5, 0.4, 0.3])
    W_encode[1, 5:10] = np.array([0.8, 0.7, 0.5, 0.4, 0.2])

    # Insulated developmental decoder W_decode (12 traits x 2 latent dials)
    # Traits 0..5 form Module 1 (craniofacial); traits 6..11 form Module 2 (limb/allometric).
    W_decode = np.zeros((n_traits, 2))
    W_decode[:6, 0] = np.linspace(0.8, 1.2, 6)
    W_decode[6:, 1] = np.linspace(0.7, 1.1, 6)

    def check_viability(P: np.ndarray, axial_load: np.ndarray | None = None) -> np.ndarray:
        """Stage-1 internal viability filter requiring intra-module coordination."""
        module1_spread = np.std(P[:, :6], axis=1)
        module2_spread = np.std(P[:, 6:], axis=1)
        coordinated = (module1_spread + module2_spread) < 0.45
        if axial_load is None:
            return coordinated
        return coordinated & (axial_load < 4.5)

    def evaluate_beanbag(u: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Model 1: Flat identity map (D = I) with no coordinate compression or buffering."""
        P = u[:, :n_traits]
        return P, check_viability(P)

    def evaluate_operator(
        u: np.ndarray, buffer_intact: bool = True
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """Model 2 & 3: Low-rank buffered operator D (intact vs. buffer knockout)."""
        if buffer_intact:
            z = u @ W_encode.T
            decoder_noise = np.zeros((u.shape[0], n_traits))
        else:
            # Knockout leaks cryptic variation from ker(D) and breaks TAD trait insulation
            encoder_leak = rng.normal(0.0, 0.55, size=(u.shape[0], 2, n_loci))
            W_damaged = W_encode[None, :, :] + 0.45 * encoder_leak
            z = np.einsum("ij,ikj->ik", u, W_damaged)
            decoder_noise = rng.normal(0.0, 0.25, size=(u.shape[0], n_traits))

        # Bistable categorical threshold on Dial 1
        z_switch = z.copy()
        z_switch[:, 0] = np.where(
            z[:, 0] > 1.1,
            2.2 + 0.15 * (z[:, 0] - 1.1),
            0.2 + 0.15 * z[:, 0],
        )

        P = z_switch @ W_decode.T + decoder_noise
        axial_load = np.abs(z[:, 0]) + np.abs(z[:, 1])
        return P, check_viability(P, axial_load), z_switch[:, 0]

    P_flat, viable_flat = evaluate_beanbag(u_novel)
    _, _, dial1_anc = evaluate_operator(u_ancestral, buffer_intact=True)
    P_intact, viable_intact, dial1_nov = evaluate_operator(u_novel, buffer_intact=True)
    P_ko, viable_ko, _ = evaluate_operator(u_novel, buffer_intact=False)

    print("=== Benchmark Results: P = D[f(G, E)] ===")
    print("1. Flat Beanbag Model (D = I) in Novel Environment E1:")
    print(f"   Stage-1 embryonic viability           : {viable_flat.mean() * 100:5.1f}%")
    print(f"   Effective phenotypic dimensionality   : {effective_rank(P_flat):5.2f} / {n_traits} traits\n")

    print("2. Intact Developmental Operator (D_intact):")
    print(f"   Stage-1 embryonic viability in E1     : {viable_intact.mean() * 100:5.1f}%")
    print(f"   Effective phenotypic dimensionality   : {effective_rank(P_intact):5.2f} / {n_traits} traits")
    print(
        f"   Discrete morph P2 frequency (E0 -> E1): "
        f"{(dial1_anc > 1.5).mean() * 100:4.1f}% -> {(dial1_nov > 1.5).mean() * 100:5.1f}%\n"
    )

    print("3. Architecture-Disablement Knockout (D_knockout) in E1:")
    print(f"   Stage-1 embryonic viability           : {viable_ko.mean() * 100:5.1f}%")
    print(f"   Effective phenotypic dimensionality   : {effective_rank(P_ko):5.2f} / {n_traits} traits")


if __name__ == "__main__":
    run_simulation()
