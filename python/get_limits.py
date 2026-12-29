#!/usr/bin/env python3
"""
Expected limits on sigma(ZH) x BR(H->SS->4K) for each region
"""

import os
import runpy
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import ROOT

try:
    import mplhep as hep
    plt.style.use(hep.style.CMS)
except Exception:
    pass

BASE_DIR = "/ceph/salshamaily/hss4K_FCCee/"
sys.path.insert(0, BASE_DIR + "python")
from signal_process_name import sample_name, CHANNELS, MASSES, CTAUS, BR_REF

plt.rcParams.update({"font.size": 20})
ROOT.gROOT.SetBatch(True)

DATACARD_DIR = BASE_DIR + "combine/datacards/122026"
OUT_DIR      = BASE_DIR + "analysis/plots_output/statistics/122026"
COMBINE_FILE = "higgsCombineTest.AsymptoticLimits.mH120.root"

# cross sections come from analysis_final.py
PROC_DICT = runpy.run_path(BASE_DIR + "analysis/analysis_final.py")["procDictAdd"]

REGION_LABEL = {
    "combined": r"$Z\rightarrow \ell\ell,\ \nu\bar{\nu},\ q\bar{q},\ \tau\tau$",
    "ll":       r"$Z\rightarrow \ell^+\ell^-$",
    "nunu":     r"$Z\rightarrow \nu\bar{\nu}$",
    "qq":       r"$Z\rightarrow q\bar{q}$",
    "tautau":   r"$Z\rightarrow \tau^+\tau^-$",
}
QUANTILES = {"m2": 0.025, "m1": 0.16, "exp": 0.50, "p1": 0.84, "p2": 0.975}
PROC_TEXT = r"$e^+e^-\rightarrow ZH,\ H\rightarrow SS$"
Y_LABEL   = r"$\sigma(ZH)\times\mathrm{BR}(H\rightarrow SS\rightarrow K^+K^-K^+K^-)$ [pb]"

def read_limits(path):
    if not os.path.isfile(path):
        return None
    tf = ROOT.TFile.Open(path)
    tree = tf.Get("limit") if tf and not tf.IsZombie() else None
    if not tree:
        return None
    found = {}
    for entry in tree:
        for key, q in QUANTILES.items():
            if abs(entry.quantileExpected - q) < 2e-3:
                found[key] = float(entry.limit)
    tf.Close()
    return found if len(found) == len(QUANTILES) else None

def load_rows(region):
    rows = []
    for ctau in CTAUS:
        for mass in MASSES:
            name = sample_name("Z", mass, ctau)
            lim = read_limits(os.path.join(DATACARD_DIR, region, name, COMBINE_FILE))
            if lim is None:
                print(f"skip {region} {name}: no usable Combine output")
                continue
            # sum over all Z decays, so every region is a limit on the same quantity
            xsec = sum(PROC_DICT[sample_name(ch, mass, ctau)]["crossSection"] for ch in CHANNELS)
            row = {k: r * BR_REF * xsec for k, r in lim.items()}
            row.update(mass=mass, ctau=ctau, r=lim["exp"], br=lim["exp"] * BR_REF)
            rows.append(row)
    return rows

def paint_brazil(ax, pts):
    ma, m2, m1, exp, p1, p2 = (np.array([p[k] for p in pts])
                               for k in ("mass", "m2", "m1", "exp", "p1", "p2"))
    fill_2s = ax.fill_between(ma, m2, p2, color="gold", zorder=1)
    fill_1s = ax.fill_between(ma, m1, p1, color="limegreen", zorder=2)
    line, = ax.plot(ma, exp, color="black", linestyle="--", marker="o",
                    markersize=7, linewidth=2, zorder=4)
    if len(ma) > 1:
        ax.set_xlim(ma.min(), ma.max())
    ax.set_ylim(0.0, p2.max() * 1.4)
    ax.ticklabel_format(axis="y", style="sci", scilimits=(0, 0))
    return [line, fill_1s, fill_2s], ["Expected limit", "68% expected", "95% expected"]

def draw_each_ctau(rows, region):
    for ctau in CTAUS:
        pts = [r for r in rows if r["ctau"] == ctau]
        if not pts:
            continue
        fig, ax = plt.subplots(figsize=(10, 10))
        handles, labels = paint_brazil(ax, pts)
        ax.set_xlabel(r"$m_S$ [GeV]")
        ax.set_ylabel(Y_LABEL)
        ax.set_title(r"$\mathbf{FCC\!-\!ee\ Simulation\ (Delphes)}$", loc="left", fontsize=20)
        ax.set_title(r"$10.8\,\mathrm{ab}^{-1}$ (240 GeV)", loc="right", fontsize=19)
        ax.text(0.03, 0.95, "\n".join([PROC_TEXT, REGION_LABEL[region], rf"$c\tau_S$ = {ctau}"]),
                transform=ax.transAxes, fontsize=16, va="top", ha="left", linespacing=1.6)
        ax.legend(handles, labels, loc="upper right", frameon=False, fontsize=15)
        fig.subplots_adjust(left=0.18, right=0.97, bottom=0.12, top=0.92)
        out = os.path.join(OUT_DIR, f"limit_{region}_{ctau}.pdf")
        fig.savefig(out)
        plt.close(fig)
        print(f"Wrote {out}")

def draw_all_ctau(rows, region):
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    handles, labels = [], []
    for ax, ctau in zip(axes.ravel(), CTAUS):
        ax.set_title(rf"$c\tau_S$ = {ctau}", fontsize=16)
        ax.set_xlabel(r"$m_S$ [GeV]", fontsize=14)
        ax.set_ylabel(r"$\sigma\times\mathrm{BR}$ [pb]", fontsize=14)
        ax.tick_params(labelsize=12)
        ax.yaxis.get_offset_text().set_fontsize(12)
        pts = [r for r in rows if r["ctau"] == ctau]
        if pts:
            handles, labels = paint_brazil(ax, pts)
        else:
            ax.text(0.5, 0.5, "no Combine output", ha="center", transform=ax.transAxes)
    fig.suptitle(PROC_TEXT + ", " + REGION_LABEL[region]
                 + r", $\sqrt{s}=240$ GeV, $\mathcal{L}=10.8$ ab$^{-1}$", fontsize=16, y=0.98)
    fig.legend(handles, labels, loc="upper center", ncol=3, frameon=False,
               fontsize=14, bbox_to_anchor=(0.5, 0.95))
    fig.subplots_adjust(left=0.10, right=0.98, bottom=0.08, top=0.86, wspace=0.28, hspace=0.35)
    out = os.path.join(OUT_DIR, f"limitsall_{region}.pdf")
    fig.savefig(out)
    plt.close(fig)
    print(f"Wrote {out}")

def save_summary(all_rows):
    txt = [f"{'region':<9} {'mS [GeV]':>8} {'ctau':>5} {'r_exp':>10} {'BR_exp':>11} {'sigmaBR_exp [pb]':>17}  note"]
    csv = ["region,mass_GeV,ctau,r_exp,BR_exp,sigmaBR_exp_pb,note"]
    for region, rows in all_rows.items():
        if not rows:
            continue
        for mass in MASSES:
            cands = [r for r in rows if r["mass"] == mass]
            for r in cands:
                note = ""
                if len(cands) > 1 and r is min(cands, key=lambda x: x["exp"]):
                    note = "best ctau"
                elif len(cands) > 1 and r is max(cands, key=lambda x: x["exp"]):
                    note = "worst ctau"
                txt.append(f"{region:<9} {mass:>8g} {r['ctau']:>5} {r['r']:>10.4g} "
                           f"{r['br']:>11.3e} {r['exp']:>17.3e}  {note}")
                csv.append(f"{region},{mass:g},{r['ctau']},{r['r']:.6g},{r['br']:.6e},{r['exp']:.6e},{note}")
        for word, pick in (("best", min), ("worst", max)):
            b = pick(rows, key=lambda x: x["exp"])
            txt.append(f"--> {region} {word} overall: mS={b['mass']:g} GeV, ctau={b['ctau']}, "
                       f"BR={b['br']:.3e}, sigmaBR={b['exp']:.3e} pb")
        txt.append("")
    print("\n" + "\n".join(txt))
    for name, lines in (("limits_summary.txt", txt), ("limits_summary.csv", csv)):
        with open(os.path.join(OUT_DIR, name), "w") as fh:
            fh.write("\n".join(lines) + "\n")

if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    all_rows = {region: load_rows(region) for region in REGION_LABEL}
    if not any(all_rows.values()):
        raise SystemExit("No usable Combine outputs")
    save_summary(all_rows)
    for region, rows in all_rows.items():
        if rows:
            draw_each_ctau(rows, region)
            draw_all_ctau(rows, region)