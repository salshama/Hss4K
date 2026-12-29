#!/usr/bin/env python3
"""
Expected number of H->SS->4K events before selection: N = L * sigma * f_dec, for BR(H->SS) = 1
"""

import runpy
import sys
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LogNorm

BASE_DIR = "/ceph/salshamaily/hss4K_FCCee/"
sys.path.insert(0, BASE_DIR + "python")
from signal_process_name import sample_name, CHANNELS, MASSES, CTAUS

CTAU_MM       = {"1mm": 1.0, "10mm": 10.0, "1m": 1000.0, "2m": 2000.0}
sqrt_s        = 240.0
mh            = 125.0
mz            = 91.2
ldet          = 2.0       # effective detector radius [m]
HBAR_C_GEV_MM = 1.973269804e-13
out_plot_path = Path(BASE_DIR + "analysis/plots_output/param_space/122026")

# cross sections and luminosity come from analysis_final.py
final     = runpy.run_path(BASE_DIR + "analysis/analysis_final.py")
PROC_DICT = final["procDictAdd"]
int_lumi  = final["intLumi"]   # pb^-1

JOBS = {
    "ee":     (["ee"],         r"$Z\to e^+e^-$"),
    "mumu":   (["mumu"],       r"$Z\to\mu^+\mu^-$"),
    "ll":     (["ee", "mumu"], r"$Z\to\ell^+\ell^-$"),
    "tautau": (["tautau"],     r"$Z\to\tau^+\tau^-$"),
    "qq":     (["qq"],         r"$Z\to q\bar{q}$"),
    "nunu":   (["nunu"],       r"$Z\to\nu\bar{\nu}$"),
    "all":    (CHANNELS,       r"all $Z$ decays"),
}

def scalar_lab_components(betah, gammah, estar, pstar, costheta):
    pz = gammah * (pstar * costheta + betah * estar)
    pt = pstar * np.sqrt(np.clip(1.0 - costheta ** 2, 0.0, None))
    return pz, pt

def f_dec(ms, ctau_m, n_costheta=4000):
    """Probability that both scalars decay within the radius ldet."""
    eh = (sqrt_s ** 2 + mh ** 2 - mz ** 2) / (2.0 * sqrt_s)
    betah, gammah = np.sqrt(eh ** 2 - mh ** 2) / eh, eh / mh
    estar = mh / 2.0
    pstar = np.sqrt(estar ** 2 - ms ** 2)
    costheta = np.linspace(-1.0, 1.0, n_costheta)
    prob = np.ones(n_costheta)
    for sign in (1.0, -1.0):
        _, pt = scalar_lab_components(betah, gammah, estar, pstar, sign * costheta)
        l_perp = pt / ms * ctau_m   # mean transverse decay length [m]
        with np.errstate(divide="ignore"):
            prob *= np.where(l_perp > 0, 1.0 - np.exp(-ldet / l_perp), 0.0)
    trapz_fn = getattr(np, "trapezoid", None) or np.trapz
    return 0.5 * trapz_fn(prob, costheta)

def draw_heatmap(vals, x_labels, y_labels, x_title, y_title, name, subtitle):
    fig, ax = plt.subplots(figsize=(10, 5.5))
    vmin, vmax = vals.min(), vals.max()
    im = ax.imshow(vals, aspect="auto", origin="lower", cmap="viridis",
                   norm=LogNorm(vmin=vmin, vmax=vmax))
    for (i, j), val in np.ndenumerate(vals):
        ax.text(j, i, f"{val:.1e}", ha="center", va="center", fontsize=7,
                color="white" if val < np.sqrt(vmin * vmax) else "black")
    ax.set_xticks(range(len(x_labels)))
    ax.set_xticklabels(x_labels, rotation=45, ha="right")
    ax.set_yticks(range(len(y_labels)))
    ax.set_yticklabels(y_labels)
    ax.set_xlabel(x_title, fontsize=12)
    ax.set_ylabel(y_title, fontsize=12)
    ax.set_title(
        r"$e^+e^-\to ZH,\ H\to SS\to K^{+}K^{-}K^{+}K^{-}$, " + subtitle
        + f"\n$\\sqrt{{s}}={sqrt_s:.0f}$ GeV, "
        + rf"$\mathcal{{L}}={int_lumi / 1e6:.1f}\,\mathrm{{ab}}^{{-1}}$, BR$(H\to SS)=1$"
        + r"; $N=\mathcal{L}\sigma f_{\mathrm{dec}}$ (geometric, not selected)", fontsize=12)
    fig.colorbar(im, ax=ax, pad=0.02).set_label(r"$N_{\rm events}$", fontsize=12)
    fig.tight_layout()
    fig.savefig(out_plot_path / f"{name}.png", dpi=300)
    fig.savefig(out_plot_path / f"{name}.pdf")
    plt.close(fig)
    print(f"Saved {out_plot_path / name}")

if __name__ == "__main__":
    out_plot_path.mkdir(parents=True, exist_ok=True)
    fdec = np.array([[f_dec(m, CTAU_MM[t] / 1000.0) for m in MASSES] for t in CTAUS])
    mass_labels  = [f"{m:g}" for m in MASSES]
    width_labels = [f"{HBAR_C_GEV_MM / CTAU_MM[t]:.2e}" for t in CTAUS]

    for name, (channels, subtitle) in JOBS.items():
        xsec = np.array([[sum(PROC_DICT[sample_name(c, m, t)]["crossSection"] for c in channels)
                          for m in MASSES] for t in CTAUS])
        n_events = int_lumi * xsec * fdec
        print(f"\n=== {name} ===\nm_S [GeV] |  ctau |      fdec | xsec [pb] |  n_events")
        for i, t in enumerate(CTAUS):
            for j, m in enumerate(MASSES):
                print(f"{m:>9g} | {t:>5} | {fdec[i, j]:.3e} | {xsec[i, j]:.3e} | {n_events[i, j]:.3e}")
        draw_heatmap(n_events, mass_labels, CTAUS, r"$m_S$ [GeV]", r"$c\tau_S$",
                     f"scalar_parameter_space_ctau_{name}", subtitle)
        if name == "all":
            draw_heatmap(n_events.T, width_labels, mass_labels, r"$\Gamma_S$ [GeV]", r"$m_S$ [GeV]",
                         "scalar_parameter_space_gamma", subtitle)