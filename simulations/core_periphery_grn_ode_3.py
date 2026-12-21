#!/usr/bin/env python3
"""
core_periphery_grn_ode.py

Standalone, reproducible proof-of-concept simulation instantiating a
core-periphery developmental operator:

    P = D_core(x_0, lambda_periph(G_periph, E, eps))

using a 6-state nonlinear Hill-kinetics ODE with NO hand-coded low-rank
encoder or decoder matrices (W_enc, W_dec). Companion technical rationale:
simulations/core_periphery_grn_ode.md

Naming clarifications (from independent mathematical audit):
  - c_amp    : feedback-amplitude modifier (called `c_coop` in the earlier
               rationale draft; the Hill cooperativity exponent stays fixed at n=4).
  - k_tissue : downstream lateral tissue coupling between x2, x3, x4 (called
               `k_coup` in the earlier rationale draft; renamed to avoid
               collision with ecological-reproductive coupling gamma_repro in A_D).

Audit transparency notes built into stdout:
  - Because g_bias and g_rep enter (dx0, dx1) directly as (1, 0) and (0, 1),
    the chain rule forces exact linear identities:
        s_E   = s_g_bias - 0.35 * s_g_rep
        s_eps = 0.60 * s_g_bias - 0.30 * s_g_rep
    reducing the 8 core inputs to at most 6 independent input pathways.
  - Because g_out enters only dx5, its sensitivity vector is analytically
    (0, 0, 0, 1 - exp(-T))^T regardless of core feedback strength.
  - Panel 4 uses normalized relative fitness (probs = fit / fit.sum()), so
    population size stays fixed at N = 250 with no hard extinction floor.
    The Bogert branch applies an exogenous 0.20x distance attenuation during
    gens 10-39 rather than emerging endogenously.
  - A single-start sweep at fixed T establishes a switch-like finite-time
    response; the audit printout additionally tests a high-x0 initial state
    to check for multi-start hysteresis/bistability.

Dependencies: numpy, matplotlib (scipy optional for --check-rk45).
"""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

import numpy as np


# ---------------------------------------------------------------------------
# Fixed model constants (matching simulations/core_periphery_grn_ode.md)
# ---------------------------------------------------------------------------
X0_INIT = np.array([0.55, 0.65, 1.00, 1.00, 1.00, 0.80], dtype=float)
X0_HIGH = np.array([2.20, 0.20, 1.00, 1.00, 1.00, 0.80], dtype=float)

BASELINE_PARAMS: Dict[str, float] = {
    "g_bias": 0.0,
    "g_rep": 0.0,
    "c_amp": 0.0,   # Feedback-amplitude modifier (draft label: c_coop)
    "lam_E": 0.0,
    "eps": 0.0,
    "g_out": 0.0,
    "K": 0.95,
    "d0": 1.0,
    "gamma": 1.0,
}

CORE_SENS_PARAMS: Tuple[str, ...] = (
    "g_bias",
    "g_rep",
    "c_amp",
    "lam_E",
    "eps",
    "K",
    "d0",
    "gamma",
)

EVOLVING_LOCI: Tuple[str, ...] = (
    "g_bias",
    "g_rep",
    "c_amp",
    "K",
    "d0",
    "gamma",
    "g_out",
)

REGIMES: Dict[str, Tuple[float, float]] = {
    "intact": (1.0, 1.0),
    "intermediate": (0.5, 0.5),
    "knockout": (0.15, 0.10),
}

DEFAULT_SEEDS: Tuple[int, ...] = (3, 7, 13, 29, 41)


# ---------------------------------------------------------------------------
# ODE system and integrators
# ---------------------------------------------------------------------------
def hill(u: np.ndarray | float, k: np.ndarray | float, n: int = 4) -> np.ndarray | float:
    """Standard Hill activation H_n(u; K) = u_+^n / (K^n + u_+^n)."""
    u_pos = np.maximum(u, 0.0)
    un = u_pos ** n
    kn = k ** n
    return un / (kn + un)


def ode_rhs(
    x: np.ndarray,
    params: Dict[str, float],
    alpha_buf: float = 1.0,
    k_tissue: float = 1.0,
) -> np.ndarray:
    """Right-hand side for a single 6-state developmental trajectory."""
    x0, x1, x2, x3, x4, x5 = x

    g_bias = params["g_bias"]
    g_rep = params["g_rep"]
    c_amp = params["c_amp"]
    lam_E = params["lam_E"]
    eps = params["eps"]
    g_out = params["g_out"]
    K = params["K"]
    d0 = params["d0"]
    gamma = params["gamma"]

    a_core = 2.6 * alpha_buf * (1.0 + 0.35 * c_amp)
    r_core = a_core

    act0 = hill(x0, K, 4) * (1.0 - 0.85 * hill(x1, 0.9 * K, 4))
    act1 = hill(x1, K, 4) * (1.0 - 0.85 * hill(x0, 0.9 * K, 4))

    dx0 = (0.35 + g_bias + lam_E + 0.60 * eps + a_core * act0) - d0 * x0
    dx1 = (0.45 + g_rep - 0.35 * lam_E - 0.30 * eps + r_core * act1) - x1

    s0 = hill(x0, 0.90, 3)
    s1_inv = 1.0 / (1.0 + 0.80 * max(float(x1), 0.0))

    dx2 = 0.80 + gamma * (1.40 * s0 + 0.16 * x0) + k_tissue * (0.26 * x3 + 0.18 * x4) - 0.95 * x2
    dx3 = 0.70 + gamma * (1.15 * s0 + 0.35 * s1_inv) + k_tissue * (0.28 * x2 + 0.16 * x4) - 1.00 * x3
    dx4 = 0.90 + gamma * (1.05 * s0 + 0.45 * s1_inv) + k_tissue * (0.18 * x2 + 0.22 * x3) - 1.05 * x4
    dx5 = 0.80 + 0.15 * gamma * s0 + g_out + k_tissue * (0.02 * x2) - 1.00 * x5

    return np.array([dx0, dx1, dx2, dx3, dx4, dx5], dtype=float)


def ode_rhs_batch(
    X: np.ndarray,
    params: Dict[str, np.ndarray | float],
    alpha_buf: float = 1.0,
    k_tissue: float = 1.0,
) -> np.ndarray:
    """Vectorized RHS for X of shape (N, 6)."""
    x0, x1, x2, x3, x4, x5 = X[:, 0], X[:, 1], X[:, 2], X[:, 3], X[:, 4], X[:, 5]

    g_bias = params["g_bias"]
    g_rep = params["g_rep"]
    c_amp = params["c_amp"]
    lam_E = params["lam_E"]
    eps = params["eps"]
    g_out = params["g_out"]
    K = params["K"]
    d0 = params["d0"]
    gamma = params["gamma"]

    a_core = 2.6 * alpha_buf * (1.0 + 0.35 * c_amp)
    r_core = a_core

    act0 = hill(x0, K, 4) * (1.0 - 0.85 * hill(x1, 0.9 * K, 4))
    act1 = hill(x1, K, 4) * (1.0 - 0.85 * hill(x0, 0.9 * K, 4))

    dx0 = (0.35 + g_bias + lam_E + 0.60 * eps + a_core * act0) - d0 * x0
    dx1 = (0.45 + g_rep - 0.35 * lam_E - 0.30 * eps + r_core * act1) - x1

    s0 = hill(x0, 0.90, 3)
    s1_inv = 1.0 / (1.0 + 0.80 * np.maximum(x1, 0.0))

    dx2 = 0.80 + gamma * (1.40 * s0 + 0.16 * x0) + k_tissue * (0.26 * x3 + 0.18 * x4) - 0.95 * x2
    dx3 = 0.70 + gamma * (1.15 * s0 + 0.35 * s1_inv) + k_tissue * (0.28 * x2 + 0.16 * x4) - 1.00 * x3
    dx4 = 0.90 + gamma * (1.05 * s0 + 0.45 * s1_inv) + k_tissue * (0.18 * x2 + 0.22 * x3) - 1.05 * x4
    dx5 = 0.80 + 0.15 * gamma * s0 + g_out + k_tissue * (0.02 * x2) - 1.00 * x5

    return np.stack([dx0, dx1, dx2, dx3, dx4, dx5], axis=1)


def integrate_rk4(
    params: Dict[str, float],
    alpha_buf: float = 1.0,
    k_tissue: float = 1.0,
    T: float = 14.0,
    dt: float = 0.10,
    x_init: np.ndarray = X0_INIT,
    record_trajectory: bool = False,
) -> np.ndarray:
    """Fixed-step 4th-order Runge-Kutta integrator with non-negativity clamp."""
    n_steps = int(round(T / dt))
    x = x_init.copy()
    traj = [x.copy()] if record_trajectory else None
    for _ in range(n_steps):
        k1 = ode_rhs(x, params, alpha_buf, k_tissue)
        k2 = ode_rhs(x + 0.5 * dt * k1, params, alpha_buf, k_tissue)
        k3 = ode_rhs(x + 0.5 * dt * k2, params, alpha_buf, k_tissue)
        k4 = ode_rhs(x + dt * k3, params, alpha_buf, k_tissue)
        x = np.maximum(x + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4), 0.0)
        if traj is not None:
            traj.append(x.copy())
    if traj is not None:
        return np.array(traj, dtype=float)
    return x


def integrate_rk4_batch(
    params: Dict[str, np.ndarray | float],
    n_ind: int,
    alpha_buf: float = 1.0,
    k_tissue: float = 1.0,
    T: float = 10.0,
    dt: float = 0.20,
    x_init: np.ndarray = X0_INIT,
) -> np.ndarray:
    """Vectorized fixed-step RK4 returning terminal states of shape (n_ind, 6)."""
    X = np.tile(x_init, (n_ind, 1))
    n_steps = int(round(T / dt))
    for _ in range(n_steps):
        k1 = ode_rhs_batch(X, params, alpha_buf, k_tissue)
        k2 = ode_rhs_batch(X + 0.5 * dt * k1, params, alpha_buf, k_tissue)
        k3 = ode_rhs_batch(X + 0.5 * dt * k2, params, alpha_buf, k_tissue)
        k4 = ode_rhs_batch(X + dt * k3, params, alpha_buf, k_tissue)
        X = np.maximum(X + (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4), 0.0)
    return X


def make_params(**overrides: float) -> Dict[str, float]:
    """Copy baseline parameters with optional overrides."""
    p = dict(BASELINE_PARAMS)
    p.update(overrides)
    return p


# ---------------------------------------------------------------------------
# Panel 1: Cue sweep & multi-start hysteresis check
# ---------------------------------------------------------------------------
def run_cue_sweep(
    lam_grid: np.ndarray,
    T: float = 14.0,
    dt: float = 0.10,
) -> Dict[str, np.ndarray]:
    """Evaluate terminal core phenotype x2..x4 across lambda_E for intact vs. knockout."""
    out: Dict[str, np.ndarray] = {"lam_grid": lam_grid}
    for label, (ab, kt) in (("intact", REGIMES["intact"]), ("knockout", REGIMES["knockout"])):
        states = np.array([integrate_rk4(make_params(lam_E=float(lam)), ab, kt, T=T, dt=dt) for lam in lam_grid])
        out[label] = states[:, 2:5]
        # High-x0 start checks genuine multistability / hysteresis
        states_hi = np.array(
            [integrate_rk4(make_params(lam_E=float(lam)), ab, kt, T=T, dt=dt, x_init=X0_HIGH) for lam in lam_grid]
        )
        out[f"{label}_high_init"] = states_hi[:, 2:5]
    return out


# ---------------------------------------------------------------------------
# Panel 2: Local sensitivity clustering, outlier angle & d_eff
# ---------------------------------------------------------------------------
def unsigned_angle_deg(u: np.ndarray, v: np.ndarray) -> float:
    """Unsigned angle in [0, 90] degrees between two vectors."""
    nu = float(np.linalg.norm(u))
    nv = float(np.linalg.norm(v))
    if nu < 1e-15 or nv < 1e-15:
        return float("nan")
    cos_val = float(np.clip(abs(np.dot(u, v)) / (nu * nv), 0.0, 1.0))
    return float(np.degrees(np.arccos(cos_val)))


def leading_unit_axis(vecs: Sequence[np.ndarray]) -> np.ndarray:
    """First right singular vector of unit-normalized sensitivity vectors."""
    U = np.array([v / np.linalg.norm(v) for v in vecs], dtype=float)
    _, _, vt = np.linalg.svd(U, full_matrices=False)
    return vt[0]


def expected_random_unsigned_angle_r4_deg() -> float:
    """
    Exact E[theta] for two independent isotropic unit vectors in R^4 with
    unsigned angle theta in [0, pi/2]:
        int_0^{pi/2} theta * sin^2(theta) dtheta / int_0^{pi/2} sin^2(theta) dtheta
    Evaluated analytically via numerical quadrature on a fine midpoint grid.
    """
    th = np.linspace(0.0, np.pi / 2.0, 200_000)
    w = np.sin(th) ** 2
    num = float(np.trapezoid(th * w, th)) if hasattr(np, "trapezoid") else float(np.trapz(th * w, th))
    den = float(np.trapezoid(w, th)) if hasattr(np, "trapezoid") else float(np.trapz(w, th))
    return float(np.degrees(num / den))


def participation_ratio(P: np.ndarray) -> float:
    """Effective phenotypic dimensionality d_eff = (sum lambda)^2 / sum(lambda^2)."""
    cov = np.cov(P, rowvar=False)
    eigs = np.linalg.eigvalsh(cov)
    eigs = eigs[eigs > 1e-12]
    return float((np.sum(eigs) ** 2) / np.sum(eigs ** 2))


def compute_sensitivity_diagnostics(
    alpha_buf: float,
    k_tissue: float,
    lam_E0: float = 0.05,
    h: float = 1e-4,
    T: float = 14.0,
    dt: float = 0.10,
    n_deff: int = 600,
    pert_sd: float = 0.05,
    seed: int = 42,
) -> Dict[str, object]:
    """Compute central-difference sensitivity vectors s_k in R^4 and alignment metrics."""
    base = make_params(lam_E=lam_E0)
    sens: Dict[str, np.ndarray] = {}
    for name in (*CORE_SENS_PARAMS, "g_out"):
        pp = dict(base)
        pm = dict(base)
        pp[name] += h
        pm[name] -= h
        xp = integrate_rk4(pp, alpha_buf, k_tissue, T=T, dt=dt)[2:6]
        xm = integrate_rk4(pm, alpha_buf, k_tissue, T=T, dt=dt)[2:6]
        sens[name] = (xp - xm) / (2.0 * h)

    core_vecs = [sens[name] for name in CORE_SENS_PARAMS]
    pairwise = [
        unsigned_angle_deg(core_vecs[i], core_vecs[j])
        for i in range(len(core_vecs))
        for j in range(i + 1, len(core_vecs))
    ]
    v_hat = leading_unit_axis(core_vecs)
    angles_from_v = {name: unsigned_angle_deg(sens[name], v_hat) for name in (*CORE_SENS_PARAMS, "g_out")}

    # Exact chain-rule linear dependence check
    resid_E = float(np.linalg.norm(sens["lam_E"] - (sens["g_bias"] - 0.35 * sens["g_rep"])))
    resid_eps = float(np.linalg.norm(sens["eps"] - (0.60 * sens["g_bias"] - 0.30 * sens["g_rep"])))

    # Analytical g_out sensitivity: (0, 0, 0, 1 - exp(-T))^T
    s_out_exact = np.array([0.0, 0.0, 0.0, 1.0 - np.exp(-T)], dtype=float)
    resid_out = float(np.linalg.norm(sens["g_out"] - s_out_exact))

    # Effective dimensionality across isotropic peripheral perturbations
    rng = np.random.default_rng(seed)
    dv = rng.normal(0.0, pert_sd, size=(n_deff, 9))
    p_batch: Dict[str, np.ndarray | float] = {
        "g_bias": dv[:, 0],
        "g_rep": dv[:, 1],
        "c_amp": dv[:, 2],
        "lam_E": lam_E0 + dv[:, 3],
        "eps": dv[:, 4],
        "K": np.maximum(0.95 + dv[:, 5], 0.20),
        "d0": np.maximum(1.0 + dv[:, 6], 0.20),
        "gamma": np.maximum(1.0 + dv[:, 7], 0.10),
        "g_out": dv[:, 8],
    }
    P_cloud = integrate_rk4_batch(p_batch, n_deff, alpha_buf, k_tissue, T=T, dt=dt)[:, 2:6]
    d_eff_all = participation_ratio(P_cloud)

    p_core = dict(p_batch)
    p_core["g_out"] = np.zeros(n_deff)
    P_core = integrate_rk4_batch(p_core, n_deff, alpha_buf, k_tissue, T=T, dt=dt)[:, 2:6]
    d_eff_core = participation_ratio(P_core)

    return {
        "sens": sens,
        "v_hat": v_hat,
        "mean_pairwise_deg": float(np.mean(pairwise)),
        "max_pairwise_deg": float(np.max(pairwise)),
        "angles_from_v": angles_from_v,
        "outlier_angle_deg": angles_from_v["g_out"],
        "d_eff_all": d_eff_all,
        "d_eff_core": d_eff_core,
        "resid_E": resid_E,
        "resid_eps": resid_eps,
        "resid_out": resid_out,
    }


# ---------------------------------------------------------------------------
# Panel 3: Input substitution trajectories in trait space
# ---------------------------------------------------------------------------
def run_input_substitution(T: float = 14.0, dt: float = 0.10) -> Dict[str, object]:
    """Compare environmental induction E1 vs. genetic substitution G1 in E0."""
    ab, kt = REGIMES["intact"]
    traj_anc = integrate_rk4(make_params(lam_E=0.0), ab, kt, T=T, dt=dt, record_trajectory=True)
    traj_env = integrate_rk4(make_params(lam_E=0.30), ab, kt, T=T, dt=dt, record_trajectory=True)
    traj_gen = integrate_rk4(
        make_params(lam_E=0.0, g_rep=-0.35, K=0.80), ab, kt, T=T, dt=dt, record_trajectory=True
    )

    P1 = traj_anc[-1, 2:5]
    P_E1 = traj_env[-1, 2:5]
    P_G1 = traj_gen[-1, 2:5]
    dE = P_E1 - P1
    dG = P_G1 - P1
    cos_sim = float(np.dot(dE, dG) / (np.linalg.norm(dE) * np.linalg.norm(dG)))
    return {
        "traj_anc": traj_anc,
        "traj_env": traj_env,
        "traj_gen": traj_gen,
        "P1": P1,
        "P_E1": P_E1,
        "P_G1": P_G1,
        "cos_sim": cos_sim,
    }


# ---------------------------------------------------------------------------
# Panel 4: 65-generation forward population simulation
# ---------------------------------------------------------------------------
def run_population_branch(
    P1: np.ndarray,
    P2: np.ndarray,
    alpha_buf: float,
    k_tissue: float,
    bogert: bool = False,
    seeds: Sequence[int] = DEFAULT_SEEDS,
    n_pop: int = 250,
    n_gens: int = 65,
    mut_sd: float = 0.032,
    sel_sd: float = 0.85,
    bogert_scale: float = 0.20,
    init_sd: float = 0.02,
    T: float = 10.0,
    dt: float = 0.20,
) -> Dict[str, np.ndarray]:
    """
    Forward sexual population simulation across cue schedule:
      gens  0- 9 : lam_E = 0.00 (selection toward P1)
      gens 10-39 : lam_E = 0.30 (selection toward P2; Bogert attenuates dist by 0.20x)
      gens 40-64 : lam_E = 0.00 (selection toward P2; tests constitutive retention)
    Reports mean Euclidean error ||P - P2|| for both expressed phenotype and
    constitutive assay evaluated at lam_E = 0.
    """
    n_loci = len(EVOLVING_LOCI)
    base_vec = np.array([BASELINE_PARAMS[k] for k in EVOLVING_LOCI], dtype=float)

    err_p2_expr = np.zeros((len(seeds), n_gens), dtype=float)
    err_p2_const = np.zeros((len(seeds), n_gens), dtype=float)

    for s_idx, seed in enumerate(seeds):
        rng = np.random.default_rng(seed)
        geno = base_vec[None, :] + rng.normal(0.0, init_sd, size=(n_pop, n_loci))

        for g in range(n_gens):
            cue_on = 10 <= g <= 39
            lam_E = 0.30 if cue_on else 0.0
            sel_target = P2 if g >= 10 else P1

            p_expr: Dict[str, np.ndarray | float] = {
                name: geno[:, j] for j, name in enumerate(EVOLVING_LOCI)
            }
            p_expr["K"] = np.maximum(p_expr["K"], 0.25)
            p_expr["d0"] = np.maximum(p_expr["d0"], 0.25)
            p_expr["gamma"] = np.maximum(p_expr["gamma"], 0.10)
            p_expr["eps"] = np.zeros(n_pop, dtype=float)
            p_expr["lam_E"] = np.full(n_pop, lam_E, dtype=float)

            P_expr = integrate_rk4_batch(p_expr, n_pop, alpha_buf, k_tissue, T=T, dt=dt)[:, 2:5]
            dist_to_p2 = np.linalg.norm(P_expr - P2[None, :], axis=1)
            dist_to_sel = np.linalg.norm(P_expr - sel_target[None, :], axis=1)
            err_p2_expr[s_idx, g] = float(dist_to_p2.mean())

            # Constitutive assay in lam_E = 0
            p_const = dict(p_expr)
            p_const["lam_E"] = np.zeros(n_pop, dtype=float)
            P_const = integrate_rk4_batch(p_const, n_pop, alpha_buf, k_tissue, T=T, dt=dt)[:, 2:5]
            err_p2_const[s_idx, g] = float(np.linalg.norm(P_const - P2[None, :], axis=1).mean())

            # Relative Gaussian viability selection (no hard extinction floor)
            eff_dist = dist_to_sel * (bogert_scale if (bogert and cue_on) else 1.0)
            fit = np.exp(-0.5 * (eff_dist / sel_sd) ** 2)
            probs = fit / np.sum(fit)

            # Sexual reproduction: independent uniform recombination + Gaussian mutation
            pa = rng.choice(n_pop, size=n_pop, p=probs)
            pb = rng.choice(n_pop, size=n_pop, p=probs)
            mask = rng.random((n_pop, n_loci)) < 0.5
            geno = np.where(mask, geno[pa], geno[pb]) + rng.normal(0.0, mut_sd, size=(n_pop, n_loci))

    return {
        "expr_mean": err_p2_expr.mean(axis=0),
        "expr_std": err_p2_expr.std(axis=0),
        "const_mean": err_p2_const.mean(axis=0),
        "const_std": err_p2_const.std(axis=0),
    }


# ---------------------------------------------------------------------------
# Audit checks (analytical eigenvalues & optional adaptive RK45 check)
# ---------------------------------------------------------------------------
def downstream_matrix_eigenvalues(k_tissue: float) -> np.ndarray:
    """Eigenvalues of the feedforward linear block A(k_tissue) on (x2, x3, x4)."""
    A = np.array(
        [
            [-0.95, 0.26 * k_tissue, 0.18 * k_tissue],
            [0.28 * k_tissue, -1.00, 0.16 * k_tissue],
            [0.18 * k_tissue, 0.22 * k_tissue, -1.05],
        ],
        dtype=float,
    )
    return np.sort(np.linalg.eigvals(A).real)[::-1]


def check_rk4_vs_rk45(T: float = 14.0, dt: float = 0.10) -> Optional[Tuple[float, float]]:
    """Compare RK4 against adaptive RK45 at P1 and P2 if SciPy is available."""
    try:
        from scipy.integrate import solve_ivp
    except ImportError:
        return None

    diffs: List[float] = []
    for lam_E in (0.0, 0.30):
        p = make_params(lam_E=lam_E)
        x_rk4 = integrate_rk4(p, 1.0, 1.0, T=T, dt=dt)
        sol = solve_ivp(
            lambda _t, y: ode_rhs(y, p, 1.0, 1.0),
            (0.0, T),
            X0_INIT,
            method="RK45",
            rtol=1e-8,
            atol=1e-10,
        )
        diffs.append(float(np.max(np.abs(x_rk4 - sol.y[:, -1]))))
    return diffs[0], diffs[1]


# ---------------------------------------------------------------------------
# 2x2 Synthesis Figure
# ---------------------------------------------------------------------------
def save_synthesis_figure(
    output_path: Path,
    sweep: Dict[str, np.ndarray],
    sens_intact: Dict[str, object],
    sens_ko: Dict[str, object],
    rand_null_deg: float,
    sub: Dict[str, object],
    evo_intact: Dict[str, np.ndarray],
    evo_bogert: Dict[str, np.ndarray],
    evo_ko: Dict[str, np.ndarray],
) -> None:
    """Render and save the cleaned 2x2 Track 2 synthesis figure."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # Muted, colorblind-safe palette
    c_intact = "#1f5a7a"
    c_ko = "#b8503c"
    c_bogert = "#c28e2b"
    c_gen = "#2f855a"
    c_null = "#6b7280"

    fig, axes = plt.subplots(2, 2, figsize=(12.2, 9.0), dpi=180)
    fig.patch.set_facecolor("white")

    # Panel 1: Cue sweep
    ax = axes[0, 0]
    lam = sweep["lam_grid"]
    ax.plot(lam, sweep["intact"][:, 0], color=c_intact, lw=2.4, label="Intact (low x0 start)")
    ax.plot(
        lam, sweep["intact_high_init"][:, 0], color=c_intact, lw=1.6, ls=":",
        label="Intact (high x0 start)"
    )
    ax.plot(lam, sweep["knockout"][:, 0], color=c_ko, lw=2.2, ls="--", label="Severe knockout")
    ax.set_title("1. Switch-Like Cue Response (Trait x2 at T=14)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Environmental cue  λ_E")
    ax.set_ylabel("Terminal trait  x2(T)")
    ax.grid(alpha=0.25)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")

    # Panel 2: Bar chart of angles from leading unit axis v_hat
    ax = axes[0, 1]
    labels = list(CORE_SENS_PARAMS) + ["g_out"]
    x_pos = np.arange(len(labels))
    w = 0.37
    ang_i = [sens_intact["angles_from_v"][k] for k in labels]  # type: ignore[index]
    ang_k = [sens_ko["angles_from_v"][k] for k in labels]      # type: ignore[index]
    ax.bar(x_pos - w / 2, ang_i, width=w, color=c_intact, label="Intact")
    ax.bar(x_pos + w / 2, ang_k, width=w, color=c_ko, alpha=0.88, label="Knockout")
    ax.axhline(rand_null_deg, color=c_null, ls="--", lw=1.3, label=f"R⁴ null ({rand_null_deg:.1f}°)")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels, rotation=32, ha="right", fontsize=8.5)
    ax.set_ylim(0, 96)
    ax.set_ylabel("Unsigned angle from v̂  (deg)")
    ax.set_title("2. Sensitivity Angles From Core Axis v̂ (λ_E=0.05)", fontsize=11, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)
    ax.legend(frameon=False, fontsize=8.5, loc="upper left")

    # Panel 3: Input substitution in (x2, x3) trait space
    ax = axes[1, 0]
    ta, te, tg = sub["traj_anc"], sub["traj_env"], sub["traj_gen"]
    ax.plot(ta[:, 2], ta[:, 3], color=c_null, lw=1.8, label="Ancestral E0 (λ_E=0)")
    ax.plot(te[:, 2], te[:, 3], color=c_intact, lw=2.3, label="Env shift E1 (λ_E=0.30)")
    ax.plot(tg[:, 2], tg[:, 3], color=c_gen, lw=2.0, ls="--", label="Genetic G1 in E0 (g_rep=-0.35, K=0.80)")
    ax.scatter([ta[0, 2]], [ta[0, 3]], color="black", s=40, zorder=5, label="Start x(0)")
    ax.scatter([te[-1, 2]], [te[-1, 3]], color=c_intact, s=55, marker="o", zorder=5)
    ax.scatter([tg[-1, 2]], [tg[-1, 3]], color=c_gen, s=65, marker="x", zorder=6)
    ax.set_title(
        f"3. Input Substitution Trajectories (cos={sub['cos_sim']:.5f})",
        fontsize=11,
        fontweight="bold",
    )
    ax.set_xlabel("Trait  x2")
    ax.set_ylabel("Trait  x3")
    ax.grid(alpha=0.25)
    ax.legend(frameon=False, fontsize=8.3, loc="lower right")

    # Panel 4: 65-generation population race (mean Euclidean error ||P - P2||)
    ax = axes[1, 1]
    gens = np.arange(len(evo_intact["expr_mean"]))
    ax.axvspan(10, 39, color="#e8f1f5", alpha=0.85, label="Cue ON (λ_E=0.30)")
    ax.plot(gens, evo_intact["expr_mean"], color=c_intact, lw=2.2, label="Intact (expressed)")
    ax.plot(gens, evo_intact["const_mean"], color=c_intact, lw=1.5, ls="--", label="Intact (constitutive E0)")
    ax.plot(gens, evo_bogert["expr_mean"], color=c_bogert, lw=2.0, label="Bogert 0.20× (expressed)")
    ax.plot(gens, evo_bogert["const_mean"], color=c_bogert, lw=1.4, ls="--", label="Bogert 0.20× (constitutive E0)")
    ax.plot(gens, evo_ko["expr_mean"], color=c_ko, lw=2.2, label="Knockout (expressed)")
    ax.set_title("4. 65-Gen Evolutionary Race (5 seeds, N=250)", fontsize=11, fontweight="bold")
    ax.set_xlabel("Generation")
    ax.set_ylabel("Mean Euclidean error  ‖P − P2‖")
    ax.set_xlim(0, len(gens) - 1)
    ax.set_ylim(bottom=0.0)
    ax.grid(alpha=0.25)
    ax.legend(frameon=False, fontsize=7.6, loc="upper right", ncol=1)

    fig.suptitle(
        "Core-Periphery 6-State Hill-Kinetics ODE: Exploratory Proof-of-Concept",
        fontsize=13.5,
        fontweight="bold",
        y=0.99,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.965])
    output_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output_path, dpi=180)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------
def default_output_path() -> Path:
    here = Path(__file__).resolve()
    if here.parent.name == "simulations":
        return here.parent.parent / "assets" / "images" / "track2_synthesis_simulation.png"
    return Path("track2_synthesis_simulation.png")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Run the 6-state core-periphery Hill-kinetics ODE simulation."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=default_output_path(),
        help="Path for the 2x2 PNG synthesis figure.",
    )
    parser.add_argument("--no-plot", action="store_true", help="Skip generating the PNG figure.")
    parser.add_argument(
        "--check-rk45",
        action="store_true",
        help="Verify fixed-step RK4 against SciPy adaptive RK45 at P1 and P2.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # 1. Cue sweep (Panels 1 & target phenotypes)
    lam_grid = np.linspace(0.0, 0.30, 61)
    sweep = run_cue_sweep(lam_grid, T=14.0, dt=0.10)
    P1 = sweep["intact"][0]
    P2 = sweep["intact"][-1]
    jump_idx = np.where(np.diff(sweep["intact"][:, 0]) > 0.30)[0]
    hi_diff = float(np.max(np.abs(sweep["intact"][:, 0] - sweep["intact_high_init"][:, 0])))

    # 2. Sensitivity diagnostics & exact R^4 null
    rand_null_deg = expected_random_unsigned_angle_r4_deg()
    sens_intact = compute_sensitivity_diagnostics(*REGIMES["intact"])
    sens_mid = compute_sensitivity_diagnostics(*REGIMES["intermediate"])
    sens_ko = compute_sensitivity_diagnostics(*REGIMES["knockout"])

    # 3. Input substitution
    sub = run_input_substitution()

    # 4. 65-generation population race (averaged across 5 seeds)
    evo_intact = run_population_branch(P1, P2, *REGIMES["intact"], bogert=False)
    evo_bogert = run_population_branch(P1, P2, *REGIMES["intact"], bogert=True)
    evo_ko = run_population_branch(P1, P2, *REGIMES["knockout"], bogert=False)

    # Console report
    print("=== Core-Periphery 6-State Hill-Kinetics ODE ===")
    print(f"P1 (lam_E=0.00)           : {np.round(P1, 4).tolist()}")
    print(f"P2 (lam_E=0.30)           : {np.round(P2, 4).tolist()}")
    print(f"||P2 - P1||               : {np.linalg.norm(P2 - P1):.4f}")
    if len(jump_idx) > 0:
        j = int(jump_idx[0])
        print(f"Sharpest step (low init)  : lam_E in [{lam_grid[j]:.3f}, {lam_grid[j+1]:.3f}]")
    print(f"Max |low - high init| x2  : {hi_diff:.4f}  (checks hysteresis across T=14 sweep)")

    print("\n--- Sensitivity Clustering (lam_E=0.05, h=1e-4, R^4) ---")
    print(f"Exact random null E[theta]: {rand_null_deg:.2f} deg")
    for name, res in (
        ("Intact (1.0, 1.0)", sens_intact),
        ("Intermediate (0.5, 0.5)", sens_mid),
        ("Knockout (0.15, 0.10)", sens_ko),
    ):
        print(
            f"{name:24s} | mean={res['mean_pairwise_deg']:5.2f} deg | "
            f"max={res['max_pairwise_deg']:5.2f} deg | "
            f"outlier={res['outlier_angle_deg']:5.2f} deg | "
            f"d_eff(9p)={res['d_eff_all']:.3f}/4 | d_eff(8core)={res['d_eff_core']:.3f}/4"
        )

    print("\n--- Input Substitution (intact core) ---")
    print(f"P_E1 (lam_E=0.30)         : {np.round(sub['P_E1'], 4).tolist()}")
    print(f"P_G1 (g_rep=-0.35, K=0.80): {np.round(sub['P_G1'], 4).tolist()}")
    print(f"Cosine similarity         : {sub['cos_sim']:.6f}")

    print("\n--- 65-Gen Evolutionary Race (mean ||P - P2||, 5 seeds) ---")
    for label, evo in (
        ("Intact", evo_intact),
        ("Bogert (0.20x)", evo_bogert),
        ("Knockout", evo_ko),
    ):
        print(
            f"{label:15s} | g0={evo['expr_mean'][0]:.2f} | g10(ON)={evo['expr_mean'][10]:.2f} | "
            f"g39_expr={evo['expr_mean'][39]:.2f} | g39_const(E0)={evo['const_mean'][39]:.2f} | "
            f"g40(OFF)={evo['expr_mean'][40]:.2f} | g64={evo['expr_mean'][64]:.2f}"
        )

    print("\n--- Algebraic & Numerical Audit Checks ---")
    print(f"A(k_tissue=1.00) eigvals  : {np.round(downstream_matrix_eigenvalues(1.0), 4).tolist()}")
    print(f"A(k_tissue=0.10) eigvals  : {np.round(downstream_matrix_eigenvalues(0.10), 4).tolist()}")
    print(
        f"Chain-rule residuals (int): ||s_E - (s_bias - 0.35*s_rep)||={sens_intact['resid_E']:.2e}, "
        f"||s_eps - (0.60*s_bias - 0.30*s_rep)||={sens_intact['resid_eps']:.2e}"
    )
    print(
        f"Chain-rule residuals (mid): ||s_E - (s_bias - 0.35*s_rep)||={sens_mid['resid_E']:.2e}, "
        f"||s_eps - (0.60*s_bias - 0.30*s_rep)||={sens_mid['resid_eps']:.2e}"
    )
    print(f"Outlier analytic resid    : {sens_intact['resid_out']:.2e}  (exact=(0,0,0,1-exp(-T)))")

    if args.check_rk45:
        diffs = check_rk4_vs_rk45()
        if diffs is None:
            print("RK4 vs RK45 check         : skipped (scipy not installed)")
        else:
            print(f"RK4 vs RK45 max |diff|    : P1={diffs[0]:.2e}, P2={diffs[1]:.2e}")

    if not args.no_plot:
        save_synthesis_figure(
            args.output,
            sweep,
            sens_intact,
            sens_ko,
            rand_null_deg,
            sub,
            evo_intact,
            evo_bogert,
            evo_ko,
        )
        print(f"\nSaved figure to: {args.output}")


if __name__ == "__main__":
    main()
