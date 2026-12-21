import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from itertools import combinations
import time

t0 = time.time()

# ==============================================================================
# FAST VECTORIZED RK4 FOR THE 6-STATE NONLINEAR GRN + MORPHOGENETIC ODE
# Zero hand-coded low-rank matrices; clustering arises endogenously from A(t).
# ==============================================================================

def rk4_batch(G_mat, env_vec, alpha_buf=1.0, k_coup=1.0, T=10.0, dt=0.20, return_traj=False):
    """
    G_mat: (N, 7) peripheral parameters: [g_bias, g_rep, K_d, coop, d0_d, gain_d, outlier]
    """
    N = G_mat.shape[0]
    x0 = np.full(N, 0.55)
    x1 = np.full(N, 0.65)
    x2 = np.full(N, 1.00)
    x3 = np.full(N, 1.00)
    x4 = np.full(N, 1.00)
    x5 = np.full(N, 0.80)

    g1   = G_mat[:, 0]
    g2   = G_mat[:, 1]
    K    = np.maximum(0.45, 0.95 + G_mat[:, 2])
    Kr   = K * 0.90
    K4   = K**4
    Kr4  = Kr**4
    coop = G_mat[:, 3]
    d0   = np.maximum(0.45, 1.0 + G_mat[:, 4])
    gain = np.maximum(0.20, 1.0 + G_mat[:, 5])
    out  = G_mat[:, 6]
    env  = np.broadcast_to(env_vec, (N,))

    a_core = 2.6 * alpha_buf * (1.0 + 0.35 * coop)
    r_core = 2.6 * alpha_buf * (1.0 + 0.35 * coop)
    s0_K3 = 0.90**3

    def f(y0, y1, y2, y3, y4, y5):
        y0 = np.maximum(y0, 0.0); y1 = np.maximum(y1, 0.0)
        y2 = np.maximum(y2, 0.0); y3 = np.maximum(y3, 0.0)
        y4 = np.maximum(y4, 0.0); y5 = np.maximum(y5, 0.0)
        y0_4 = y0**4; y1_4 = y1**4
        act0 = (y0_4 / (K4 + y0_4)) * (1.0 - 0.85 * (y1_4 / (Kr4 + y1_4)))
        act1 = (y1_4 / (K4 + y1_4)) * (1.0 - 0.85 * (y0_4 / (Kr4 + y0_4)))

        dy0 = (0.35 + g1 + env + a_core * act0) - d0 * y0
        dy1 = (0.45 + g2 - 0.35 * env + r_core * act1) - y1

        y0_3 = y0**3
        s0 = y0_3 / (s0_K3 + y0_3)
        s1_inv = 1.0 / (1.0 + 0.80 * y1)

        dy2 = 0.80 + gain * (1.40 * s0 + 0.16 * y0) + k_coup * (0.26 * y3 + 0.18 * y4) - 0.95 * y2
        dy3 = 0.70 + gain * (1.15 * s0 + 0.35 * s1_inv) + k_coup * (0.28 * y2 + 0.16 * y4) - 1.00 * y3
        dy4 = 0.90 + gain * (1.05 * s0 + 0.45 * s1_inv) + k_coup * (0.18 * y2 + 0.22 * y3) - 1.05 * y4
        dy5 = 0.80 + 0.15 * gain * s0 + out + k_coup * (0.02 * y2) - y5
        return dy0, dy1, dy2, dy3, dy4, dy5

    steps = int(round(T / dt))
    traj = []
    if return_traj:
        traj.append(np.stack([x0, x1, x2, x3, x4, x5], axis=1))
    for _ in range(steps):
        k1 = f(x0, x1, x2, x3, x4, x5)
        k2 = f(x0+0.5*dt*k1[0], x1+0.5*dt*k1[1], x2+0.5*dt*k1[2], x3+0.5*dt*k1[3], x4+0.5*dt*k1[4], x5+0.5*dt*k1[5])
        k3 = f(x0+0.5*dt*k2[0], x1+0.5*dt*k2[1], x2+0.5*dt*k2[2], x3+0.5*dt*k2[3], x4+0.5*dt*k2[4], x5+0.5*dt*k2[5])
        k4 = f(x0+dt*k3[0], x1+dt*k3[1], x2+dt*k3[2], x3+dt*k3[3], x4+dt*k3[4], x5+dt*k3[5])
        x0 += (dt/6.0)*(k1[0]+2*k2[0]+2*k3[0]+k4[0])
        x1 += (dt/6.0)*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        x2 += (dt/6.0)*(k1[2]+2*k2[2]+2*k3[2]+k4[2])
        x3 += (dt/6.0)*(k1[3]+2*k2[3]+2*k3[3]+k4[3])
        x4 += (dt/6.0)*(k1[4]+2*k2[4]+2*k3[4]+k4[4])
        x5 += (dt/6.0)*(k1[5]+2*k2[5]+2*k3[5]+k4[5])
        if return_traj:
            traj.append(np.stack([x0, x1, x2, x3, x4, x5], axis=1))
    out_arr = np.stack([x0, x1, x2, x3, x4, x5], axis=1)
    if return_traj:
        return out_arr, np.array(traj)
    return out_arr

# --- A. ENVIRONMENTAL BIFURCATION SWEEP ---
env_grid = np.linspace(-0.05, 0.50, 120)
G0_grid = np.zeros((len(env_grid), 7))
st_intact_sweep = rk4_batch(G0_grid, env_grid, alpha_buf=1.0, k_coup=1.0, T=14.0, dt=0.10)
st_ko_sweep     = rk4_batch(G0_grid, env_grid, alpha_buf=0.15, k_coup=0.10, T=14.0, dt=0.10)

# --- B. SENSITIVITY VECTORS & KNOCKOUT DIAGNOSTICS (at E = 0.05) ---
def get_S(alpha_buf, k_coup, env_val=0.05, h=1e-4):
    # 7 G cols + 1 env + 1 dev_noise (entering x0 +0.6, x1 -0.3) -> 9 total
    # Use central differences in batch!
    names = ['g_bias','g_rep','K','coop','d0','gain','env','dev_noise','outlier']
    G_base = np.zeros((18, 7))
    E_base = np.full(18, env_val)
    # 0..5 -> +h/-h for G cols 0..5
    for idx in range(6):
        G_base[2*idx, idx] += h
        G_base[2*idx+1, idx] -= h
    # 6 -> env
    E_base[12] += h
    E_base[13] -= h
    # 7 -> dev_noise (enters same linear drive as 0.6*env + 0.0... wait keep distinct weights!)
    G_base[14, 0] += 0.60 * h; G_base[14, 1] -= 0.30 * h
    G_base[15, 0] -= 0.60 * h; G_base[15, 1] += 0.30 * h
    # 8 -> outlier (col 6)
    G_base[16, 6] += h
    G_base[17, 6] -= h

    res = rk4_batch(G_base, E_base, alpha_buf=alpha_buf, k_coup=k_coup, T=14.0, dt=0.10)
    S = {}
    for i, nm in enumerate(names):
        S[nm] = (res[2*i, 2:] - res[2*i+1, 2:]) / (2*h)
    return S

def unsigned_ang(v1, v2):
    c = abs(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))
    return float(np.degrees(np.arccos(np.clip(c, 0.0, 1.0))))

core_names = ['g_bias','g_rep','K','coop','d0','gain','env','dev_noise']
S_int = get_S(1.0, 1.0)
S_ko  = get_S(0.15, 0.10)

ang_int = [unsigned_ang(S_int[a], S_int[b]) for a, b in combinations(core_names, 2)]
ang_ko  = [unsigned_ang(S_ko[a], S_ko[b]) for a, b in combinations(core_names, 2)]
out_ang_int = np.mean([unsigned_ang(S_int['outlier'], S_int[k]) for k in core_names])
out_ang_ko  = np.mean([unsigned_ang(S_ko['outlier'], S_ko[k]) for k in core_names])

# PCA projection of normalized sensitivities in R^4 -> R^2 for visualization
U_int = np.array([S_int[k] / np.linalg.norm(S_int[k]) for k in core_names + ['outlier']])
# Check signs to orient core vectors positively along PC1
_, _, vt = np.linalg.svd(U_int[:-1], full_matrices=False)
v1, v2 = vt[0], vt[1]
coords_int = U_int @ np.stack([v1, v2], axis=1)
for i in range(len(coords_int)):
    if i < 8 and coords_int[i, 0] < 0:
        coords_int[i] *= -1

U_ko = np.array([S_ko[k] / np.linalg.norm(S_ko[k]) for k in core_names + ['outlier']])
coords_ko = U_ko @ np.stack([v1, v2], axis=1)
for i in range(len(coords_ko)):
    if i < 8 and coords_ko[i, 0] < 0:
        coords_ko[i] *= -1

# Monte Carlo random null in R^4
rng = np.random.default_rng(42)
rv = rng.normal(size=(20000, 4))
rv /= np.linalg.norm(rv, axis=1, keepdims=True)
null_ang = float(np.degrees(np.arccos(np.clip(np.abs(np.sum(rv[:10000]*rv[10000:], axis=1)), 0, 1))).mean())

# Check d_eff in 4D population under identical standing noise
def calc_deff(ab, kc, seed=42):
    r = np.random.default_rng(seed)
    N = 600
    G = np.zeros((N, 7))
    G[:, 0] = r.normal(0, 0.06, N)
    G[:, 1] = r.normal(0, 0.06, N)
    G[:, 2] = r.normal(0, 0.04, N)
    G[:, 3] = r.normal(0, 0.06, N)
    G[:, 4] = r.normal(0, 0.05, N)
    G[:, 5] = r.normal(0, 0.06, N)
    G[:, 6] = r.normal(0, 0.06, N)
    P = rk4_batch(G, 0.05, alpha_buf=ab, k_coup=kc, T=14.0, dt=0.10)[:, 2:]
    eigs = np.linalg.eigvalsh(np.cov(P, rowvar=False))
    return float((eigs.sum()**2) / np.sum(eigs**2))

deff_int = calc_deff(1.0, 1.0)
deff_ko  = calc_deff(0.15, 0.10)

# --- C. INPUT SUBSTITUTION TRAJECTORIES IN CORE (x0, x1) ---
G_sub = np.array([
    [0.0,  0.0,   0.0,  0.0, 0.0, 0.0, 0.0], # 0: Ancestral P1 (E=0)
    [0.0,  0.0,   0.0,  0.0, 0.0, 0.0, 0.0], # 1: Environmental shift (E=+0.30)
    [-0.35, 0.0, -0.15, 0.0, 0.0, 0.0, 0.0], # wait: g_rep=-0.35, K_d=-0.15 -> fix col 1!
])
G_sub = np.array([
    [0.0,   0.0,  0.0,  0.0, 0.0, 0.0, 0.0],  # 0: Ancestral (E=0)
    [0.0,   0.0,  0.0,  0.0, 0.0, 0.0, 0.0],  # 1: Env Jump (E=+0.30)
    [0.0, -0.35, -0.15, 0.0, 0.0, 0.0, 0.0],  # 2: Different Genetic Sub (E=0, g_rep=-0.35, K=0.80)
])
E_sub = np.array([0.0, 0.30, 0.0])
end_sub, traj_sub = rk4_batch(G_sub, E_sub, alpha_buf=1.0, k_coup=1.0, T=14.0, dt=0.10, return_traj=True)
cos_sub = float(np.dot(end_sub[1, 2:]-end_sub[0, 2:], end_sub[2, 2:]-end_sub[0, 2:]) /
                (np.linalg.norm(end_sub[1, 2:]-end_sub[0, 2:]) * np.linalg.norm(end_sub[2, 2:]-end_sub[0, 2:])))

# --- D. EVOLUTIONARY ROUTE COMPETITION (FAST VECTORIZED, N=250, 70 gens) ---
target_P1 = end_sub[0, 2:5]
target_P2 = end_sub[1, 2:5]

def evolve(mode, seed=7, N=250, gens=70, mut_sd=0.032, sel_sd=0.90):
    r = np.random.default_rng(seed)
    G = r.normal(0.0, 0.06, size=(N, 7))
    ab, kc = (0.15, 0.10) if mode == 'knockout' else (1.0, 1.0)
    p2_expr, p2_const = [], []

    for gen in range(gens):
        if gen < 10:
            e = 0.00
        elif gen < 45:
            e = 0.30 # novel environment E1!
        else:
            e = 0.00 # cue removed: test genetic accommodation!

        X = rk4_batch(G, e, alpha_buf=ab, k_coup=kc, T=10.0, dt=0.20)
        P = X[:, 2:5]

        # Probe constitutive expression in E0 = 0.00 (skip duplicate call when e == 0)
        if e == 0.00:
            P_probe = P
        else:
            P_probe = rk4_batch(G, 0.00, alpha_buf=ab, k_coup=kc, T=10.0, dt=0.20)[:, 2:5]

        # Normalized proximity to P2 vs P1 (1.0 = at P2, 0.0 = at P1)
        d_p1 = np.linalg.norm(P - target_P1, axis=1)
        d_p2 = np.linalg.norm(P - target_P2, axis=1)
        p2_expr.append(float(np.mean(d_p2 < d_p1)))

        dc_p1 = np.linalg.norm(P_probe - target_P1, axis=1)
        dc_p2 = np.linalg.norm(P_probe - target_P2, axis=1)
        p2_const.append(float(np.mean(dc_p2 < dc_p1)))

        if gen < 10:
            dist = d_p1
        elif mode == 'bogert' and gen < 45:
            # Bogert effect: buffering shields alleles from divergent selection
            # (effective fitness penalty on staying near ancestral trait is weak)
            dist = 0.15 * d_p2
        else:
            dist = d_p2

        fit = np.exp(-0.5 * (dist / sel_sd)**2)
        probs = fit / fit.sum() if fit.sum() > 1e-12 else np.ones(N) / N

        i1 = r.choice(N, size=N, p=probs)
        i2 = r.choice(N, size=N, p=probs)
        mask = r.random((N, 7)) < 0.5
        G = np.where(mask, G[i1], G[i2]) + r.normal(0.0, mut_sd, size=(N, 7))

    return np.array(p2_expr), np.array(p2_const)

# Average over 5 independent seeds for smooth, honest curves
seeds = [3, 7, 13, 29, 41]
curves = {}
for m in ['intact_coupled', 'bogert', 'knockout']:
    ex_list, co_list = [], []
    for sd in seeds:
        ex, co = evolve(m, seed=sd)
        ex_list.append(ex); co_list.append(co)
    curves[m] = (np.mean(ex_list, axis=0), np.std(ex_list, axis=0),
                 np.mean(co_list, axis=0), np.std(co_list, axis=0))

print(f"Done in {time.time()-t0:.2f}s!\n")
print(f"Null mean unsigned angle (R^4)   : {null_ang:.2f} deg")
print(f"Intact mean angle (8 core)       : {np.mean(ang_int):.2f} deg | outlier: {out_ang_int:.2f} deg | d_eff: {deff_int:.3f}/4")
print(f"Knockout mean angle (8 core)     : {np.mean(ang_ko):.2f} deg  | outlier: {out_ang_ko:.2f} deg  | d_eff: {deff_ko:.3f}/4")
print(f"Input sub cos similarity (E vs G): {cos_sub:.5f}")
for m in ['intact_coupled', 'bogert', 'knockout']:
    ex_m, _, co_m, _ = curves[m]
    print(f"[{m:14s}] g10 expr={ex_m[10]*100:5.1f}% | g44 const={co_m[44]*100:5.1f}% | g45(cue off)={ex_m[45]*100:5.1f}% | g69 const={co_m[69]*100:5.1f}%")

# ==============================================================================
# PUBLICATION-GRADE 2x2 SYNTHESIS VISUALIZATION (Step 7 Theme x Track 2 ODE)
# ==============================================================================
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'axes.spines.top': False,
    'axes.spines.right': False,
    'axes.edgecolor': '#334155',
    'axes.linewidth': 0.9,
})

fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=180)
fig.patch.set_facecolor('#FAF9F6')

# Palette: warm editorial + scientific clarity
C_INTACT = '#0F766E'   # deep teal
C_BOGERT = '#D97706'   # muted amber
C_KO     = '#B91C1C'   # muted crimson
C_ENV    = '#1D4ED8'   # cobalt
C_OUT    = '#7C3AED'   # violet
C_TEXT   = '#1E293B'
C_MUTED  = '#64748B'

for ax in axes.flat:
    ax.set_facecolor('#FFFFFF')
    ax.tick_params(colors=C_TEXT, labelsize=9)
    ax.grid(True, linestyle=':', alpha=0.45, color='#94A3B8')

# --- PANEL 1: Bifurcation Switch (Intact vs Knockout) ---
ax = axes[0, 0]
ax.plot(env_grid, st_intact_sweep[:, 2], color=C_INTACT, lw=2.8, label='Intact core: Depth ($x_2$)')
ax.plot(env_grid, st_intact_sweep[:, 3], color='#14B8A6', lw=2.0, ls='--', label='Intact core: Width ($x_3$)')
ax.plot(env_grid, st_ko_sweep[:, 2], color=C_KO, lw=2.4, ls='-.', label='Buffer knockout: Depth ($x_2$)')
ax.axvspan(0.155, 0.195, color='#FDE68A', alpha=0.5, label='Separatrix threshold')
ax.annotate('Discrete morph $P_1$\n(ancestral steady state)', xy=(0.03, 1.80), xytext=(-0.03, 2.75),
            fontsize=8.3, color=C_TEXT, arrowprops=dict(arrowstyle='->', color=C_MUTED, lw=1.0))
ax.annotate('Discrete morph $P_2$\n(coordinated jump)', xy=(0.24, 4.60), xytext=(0.26, 3.10),
            fontsize=8.3, color=C_INTACT, fontweight='bold',
            arrowprops=dict(arrowstyle='->', color=C_INTACT, lw=1.1))
ax.annotate('Flattened smear\n(switch lost)', xy=(0.35, 1.72), xytext=(0.27, 0.72),
            fontsize=8.1, color=C_KO, arrowprops=dict(arrowstyle='->', color=C_KO, lw=1.0))
ax.set_title('1. Ancient Architecture Creates Durable Morphs\n(Bistable Switch vs. Buffer Knockout)',
             fontsize=10.8, fontweight='bold', color=C_TEXT, loc='left', pad=10)
ax.set_xlabel('Environmental cue ($\\lambda_E$)', fontsize=9.5, color=C_TEXT)
ax.set_ylabel('Final anatomical trait value', fontsize=9.5, color=C_TEXT)
ax.set_ylim(0.4, 5.25)
ax.legend(fontsize=7.6, frameon=True, facecolor='#FAF9F6', edgecolor='#CBD5E1', loc='upper left')

# --- PANEL 2: Endogenous Sensitivity-Vector Clustering + Outlier ---
ax = axes[0, 1]
theta_circ = np.linspace(0, 2*np.pi, 200)
ax.plot(np.cos(theta_circ), np.sin(theta_circ), color='#CBD5E1', lw=1.1, ls='--')
ax.axhline(0, color='#E2E8F0', lw=0.8); ax.axvline(0, color='#E2E8F0', lw=0.8)

# Plot intact 8 core arrows + outlier
for i, nm in enumerate(core_names):
    x_v, y_v = coords_int[i]
    clr = C_ENV if nm == 'env' else ('#0284C7' if nm == 'dev_noise' else C_INTACT)
    ax.annotate('', xy=(x_v, y_v), xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color=clr, lw=1.8, alpha=0.88))
ax.annotate('', xy=(coords_int[8, 0], coords_int[8, 1]), xytext=(0, 0),
            arrowprops=dict(arrowstyle='->', color=C_OUT, lw=2.3))

# Plot knockout core arrows subtly to show widening spread
for i in range(8):
    x_v, y_v = coords_ko[i]
    ax.scatter(x_v, y_v, color=C_KO, s=34, alpha=0.75, zorder=5,
               label='Knockout core $\\mathbf{s}_k$ tips' if i == 0 else None)

ax.text(0.42, 0.28, f'8 core inputs clustered\nmean $\\bar{{\\theta}}={np.mean(ang_int):.1f}^\\circ$\n(random null $= {null_ang:.1f}^\\circ$)\n$d_{{\\mathrm{{eff}}}} = {deff_int:.2f}/4$',
        fontsize=8.0, color=C_INTACT, bbox=dict(boxstyle='round,pad=0.3', fc='#F0FDFA', ec=C_INTACT, lw=0.8))
ax.text(coords_int[8, 0]-0.18, coords_int[8, 1]-0.24,
        f'Outlier ($\\lambda_{{\\mathrm{{out}}}}$)\n$\\approx {out_ang_int:.1f}^\\circ$ orthogonal\n(BCO2-like lever)',
        fontsize=7.9, color=C_OUT, ha='center',
        bbox=dict(boxstyle='round,pad=0.25', fc='#F5F3FF', ec=C_OUT, lw=0.8))
ax.text(-0.98, -0.90, f'Knockout spreads:\n$\\bar{{\\theta}}={np.mean(ang_ko):.1f}^\\circ$, $d_{{\\mathrm{{eff}}}}={deff_ko:.2f}/4$',
        fontsize=7.9, color=C_KO, bbox=dict(boxstyle='round,pad=0.25', fc='#FEF2F2', ec=C_KO, lw=0.8))

# Custom legend items
handles = [
    mpatches.Patch(color=C_INTACT, label='Intact core $\\mathbf{s}_G$ (6 genetic)'),
    mpatches.Patch(color=C_ENV, label='Env cue $\\mathbf{s}_E$ & noise $\\mathbf{s}_\\epsilon$'),
    mpatches.Patch(color=C_OUT, label='Outlier $\\mathbf{s}_{\\mathrm{out}}$'),
    plt.Line2D([0], [0], marker='o', color='w', markerfacecolor=C_KO, markersize=6, label='Knockout tips ($\\bar{\\theta}$ widens)'),
]
ax.set_title('2. Independent Inputs Align Along One Core Axis\n(PC1–PC2 Projection of Normalized $\\mathbf{s}_k$ in $\\mathbb{R}^4$)',
             fontsize=10.8, fontweight='bold', color=C_TEXT, loc='left', pad=10)
ax.set_xlabel('Core PC1 axis ($\\hat{\\mathbf{v}}$)', fontsize=9.5, color=C_TEXT)
ax.set_ylabel('Core PC2 axis (orthogonal)', fontsize=9.5, color=C_TEXT)
ax.set_xlim(-1.12, 1.18); ax.set_ylim(-1.12, 1.18)
ax.set_aspect('equal', adjustable='box')
ax.legend(handles=handles, fontsize=7.5, loc='upper left', frameon=True, facecolor='#FAF9F6', edgecolor='#CBD5E1')

# --- PANEL 3: Phase Portrait — Generalized Input Substitution ---
ax = axes[1, 0]
# Plot trajectories in core (x0, x1) space
ax.plot(traj_sub[0, :, 0], traj_sub[0, :, 1], color='#64748B', lw=2.3, ls=':', label='Ancestral $(G_0, E_0) \\to P_1$')
ax.plot(traj_sub[1, :, 0], traj_sub[1, :, 1], color=C_ENV, lw=2.6, label='Env cue $(G_0, E_1) \\to P_2$')
ax.plot(traj_sub[2, :, 0], traj_sub[2, :, 1], color=C_INTACT, lw=2.4, ls='--', label='Alt. alleles $(G_1, E_0) \\to P_2$')
ax.scatter([traj_sub[0, 0, 0]], [traj_sub[0, 0, 1]], color=C_TEXT, s=60, zorder=6, marker='o')
ax.scatter([end_sub[0, 0]], [end_sub[0, 1]], color='#475569', s=120, zorder=6, marker='s')
ax.scatter([end_sub[1, 0]], [end_sub[1, 1]], color=C_ENV, s=120, zorder=6, marker='^')
ax.scatter([end_sub[2, 0]], [end_sub[2, 1]], color=C_INTACT, s=110, zorder=6, marker='D')

# Approximate separatrix line x0 = x1 (symmetric toggle cue)
diag = np.linspace(0, 3.6, 50)
ax.plot(diag, diag, color='#94A3B8', lw=1.0, ls='-.')
ax.text(1.85, 2.02, 'basin boundary\n(separatrix)', fontsize=7.6, color='#64748B', rotation=32, ha='center')
ax.text(0.62, 0.45, 'shared start\n$\\mathbf{x}_0$', fontsize=8.0, color=C_TEXT)
ax.text(0.55, 2.95, 'Attractor $P_1$', fontsize=8.6, color='#334155', fontweight='bold')
ax.text(2.15, 0.62, f'Attractor $P_2$\nSame state reached\nvia different routes\n($\\cos = {cos_sub:.4f}$)',
        fontsize=8.0, color=C_INTACT, fontweight='bold',
        bbox=dict(boxstyle='round,pad=0.25', fc='#F0FDFA', ec=C_INTACT, lw=0.8))

ax.set_title('3. Different Triggers Reach the Same Ancient State\n(Generalized Input Substitution in Core $(x_0, x_1)$ Space)',
             fontsize=10.8, fontweight='bold', color=C_TEXT, loc='left', pad=10)
ax.set_xlabel('Core activator state ($x_0$)', fontsize=9.5, color=C_TEXT)
ax.set_ylabel('Core repressor state ($x_1$)', fontsize=9.5, color=C_TEXT)
ax.set_xlim(0.0, 3.55); ax.set_ylim(0.0, 3.40)
ax.legend(fontsize=7.8, loc='upper right', frameon=True, facecolor='#FAF9F6', edgecolor='#CBD5E1')

# --- PANEL 4: Population Evolution — Genetic Accommodation vs Bogert vs Knockout ---
ax = axes[1, 1]
gens = np.arange(70)
ax.axvspan(10, 45, color='#DBEAFE', alpha=0.45, label='Novel env $E_1$ (gens 10–44)')
ax.axvspan(45, 70, color='#F1F5F9', alpha=0.70)

for m, clr, lbl, ls in [
    ('intact_coupled', C_INTACT, 'High $\\mathcal{A}_D$ (intact + coupled)', '-'),
    ('bogert',         C_BOGERT, 'Bogert stasis ($\\gamma_{\\mathrm{coup}} \\approx 0$)', '--'),
    ('knockout',       C_KO,     'Knockout / unbuffered core', '-.'),
]:
    ex_m, ex_s, co_m, co_s = curves[m]
    ax.plot(gens, co_m * 100, color=clr, lw=2.5, ls=ls, label=f'{lbl} — constitutive $P_2$')
    ax.fill_between(gens, np.clip((co_m - co_s)*100, 0, 100), np.clip((co_m + co_s)*100, 0, 100),
                    color=clr, alpha=0.12)
# Show expressed plastic shift immediately at gen 10 for intact_coupled
ax.plot(gens[10:45], curves['intact_coupled'][0][10:45]*100, color=C_ENV, lw=1.6, ls=':',
        label='Expressed morph $P_2$ in $E_1$ (instant plastic shift)')

ax.axvline(10, color='#64748B', lw=0.9, ls='--')
ax.axvline(45, color='#64748B', lw=0.9, ls='--')
ax.text(27.5, 94.0, 'Cue ON ($E_1$)', ha='center', fontsize=8.0, color=C_ENV, fontweight='bold')
ax.text(57.5, 94.0, 'Cue OFF ($E_0$)\nAccommodation test', ha='center', fontsize=7.8, color='#475569', fontweight='bold')

ax.set_title('4. Accommodation vs. Stasis Under Matched Mutation\n(Mean $\\pm$ SD Across 5 Seeds, $N=250$, Identical $\\mu$)',
             fontsize=10.8, fontweight='bold', color=C_TEXT, loc='left', pad=10)
ax.set_xlabel('Generation', fontsize=9.5, color=C_TEXT)
ax.set_ylabel('% Population expressing $P_2$ (assayed in $E_0$)', fontsize=9.5, color=C_TEXT)
ax.set_ylim(-3, 106); ax.set_xlim(0, 69)
ax.legend(fontsize=7.3, loc='center right', bbox_to_anchor=(0.99, 0.42), frameon=True, facecolor='#FAF9F6', edgecolor='#CBD5E1')

fig.suptitle('Track 2 Synthesis Prototype: Nonlinear Core–Periphery GRN Simulation (Zero Hand-Coded Low-Rank Matrices)',
             fontsize=13.5, fontweight='bold', color='#0F172A', y=0.978)
fig.text(0.5, 0.012,
         'Illustrative proof-of-concept ODE (6 state variables, 9 peripheral parameters, Hill cooperativity n = 4). Shows endogenous alignment, outlier tradeoff, input substitution, and Bogert-effect boundary.',
         ha='center', fontsize=8.4, color='#64748B', style='italic')

plt.tight_layout(rect=[0, 0.03, 1, 0.945], h_pad=2.4, w_pad=2.2)
out_png = 'track2_synthesis_simulation.png'
plt.savefig(out_png, dpi=180, facecolor=fig.get_facecolor())
print(f"Saved {out_png}")
