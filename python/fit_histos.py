#!/usr/bin/env python3
"""
For each final state (ll, nunu, qq, tautau):
1. Loads the summed background and rebins it (bkg_rebin).
2. Fits several smooth functions and picks the best one
   (or FORCE_FIT_FUNC if set).
3. Samples the fit onto the fine signal-region (SR) binning.
4. Puts every signal onto the same binning, scaled to BR(H->SS) = BR_REF.
5. Writes one ROOT file per final state and makes the plots.
"""

import colorsys
import itertools
import os
import sys
import ROOT

BASE_DIR = "/ceph/salshamaily/hss4K_FCCee/"
sys.path.insert(0, BASE_DIR + "python")
from signal_process_name import sample_name, CHANNELS, MASSES, CTAUS, BR_REF

ROOT.gROOT.SetBatch(True)

##########
# CONFIG #
##########
CATEGORIES = ["ll", "nunu", "qq", "tautau"]   # uses the cuts sel_<category>
MERGED_DIR = BASE_DIR + "merged_samples/122026"
OUTPUT_DIR = BASE_DIR + "combine/ready_samples/122026"
PLOT_DIR   = BASE_DIR + "analysis/plots_output/rebinned/122026"
DIAG_DIR   = BASE_DIR + "analysis/plots_output/statistics/122026"

energy   = 240
intLumi  = 10.8  # ab^-1
VARIABLE = "RecoHiggs_mass"

# sr_*      : fine signal-region binning (output binning)
# fit_*     : range of the background fit
# bkg_rebin : rebin factor of the background before the fit
VARIABLE_CONFIG = {
    "RecoHiggs_mass": dict(
        sr_xmin=120.0, sr_xmax=130.0, sr_nbins=100,
        fit_xmin=100.0, fit_xmax=130.0, bkg_rebin=4,
        axis_title="m_{H} [GeV]"),
    "RecoZ_mass": dict(
        sr_xmin=80.0, sr_xmax=100.0, sr_nbins=100,
        fit_xmin=50.0, fit_xmax=160.0, bkg_rebin=4,
        axis_title="m_{Z} [GeV]"),
    "scalar_0_m": dict(
        sr_xmin=0.0, sr_xmax=70.0, sr_nbins=140,
        fit_xmin=0.0, fit_xmax=100.0, bkg_rebin=2,
        axis_title="m_{S,0} [GeV]"),
    "scalar_1_m": dict(
        sr_xmin=0.0, sr_xmax=70.0, sr_nbins=140,
        fit_xmin=0.0, fit_xmax=100.0, bkg_rebin=2,
        axis_title="m_{S,1} [GeV]"),
}
cfg = VARIABLE_CONFIG[VARIABLE]

FIT_CANDIDATES = ["expo", "pol2", "pol3", "pol5"]
FORCE_FIT_FUNC = None   # one of FIT_CANDIDATES, or None for the best

# points shown in the plots (all points are written to the ROOT file)
SIGNAL_POINTS = list(itertools.product([10.0, 30.0, 60.0], ["1mm", "1m"]))

CATEGORY_LABEL = {
    "ll":     "Z #rightarrow l^{+}l^{-}",
    "nunu":   "Z #rightarrow #nu#bar{#nu}",
    "qq":     "Z #rightarrow q#bar{q}",
    "tautau": "Z #rightarrow #tau^{+}#tau^{-}",
}
COLORS = ["#e6194b", "#4363d8", "#f032e6", "#f58231", "#3cb44b"]

def point_color(point):
    i = SIGNAL_POINTS.index(point)
    if i < len(COLORS):
        return ROOT.TColor.GetColor(COLORS[i])
    rgb = colorsys.hls_to_rgb(((i * 47) % 360) / 360.0, 0.5, 0.65)
    return ROOT.TColor.GetColor("#" + "".join(f"{round(x * 255):02x}" for x in rgb))

def point_label(point):
    return f"m_{{S}} = {point[0]:g} GeV, c#tau = {point[1]}"

def get_histogram(path):
    if not os.path.isfile(path):
        return None
    tf = ROOT.TFile.Open(path)
    h = tf.Get(VARIABLE) if tf and not tf.IsZombie() else None
    if not h:
        return None
    h = h.Clone(VARIABLE)
    h.SetDirectory(0)
    tf.Close()
    return h

def integral(h, xmin, xmax):
    return h.Integral(h.FindBin(xmin), h.FindBin(xmax - 1e-6))

def peak(h):
    return h.GetBinContent(h.GetMaximumBin())

##################
# BACKGROUND FIT #
##################
def make_density_hist(h, name):
    hd = h.Clone(name)
    hd.SetDirectory(0)
    for i in range(1, hd.GetNbinsX() + 1):
        w = hd.GetBinWidth(i)
        hd.SetBinContent(i, hd.GetBinContent(i) / w)
        hd.SetBinError(i, hd.GetBinError(i) / w)
    return hd

def fit_one_candidate(h_density, func, cat):
    f1 = ROOT.TF1(f"bkg_fit_{cat}_{func}", func, cfg["fit_xmin"], cfg["fit_xmax"])
    # Q: quiet, R: use TF1 range, S: return fit result, 0: do not draw
    res = h_density.Fit(f1, "QRS0").Get()
    if not res:
        return dict(func=func, f1=f1, status=-1, chi2=0.0, ndf=0, chi2_ndf=0.0, prob=0.0)
    chi2, ndf = res.Chi2(), int(res.Ndf())
    return dict(func=func, f1=f1, status=int(res.Status()), chi2=chi2, ndf=ndf,
                chi2_ndf=chi2 / ndf if ndf > 0 else 0.0,
                prob=res.Prob() if ndf > 0 else 0.0)

def print_comparison_table(results, cat):
    print(f"\nBackground fits, {cat}, [{cfg['fit_xmin']}, {cfg['fit_xmax']}] GeV")
    print(f"{'func':<8}{'status':>8}{'chi2':>12}{'ndf':>8}{'chi2/ndf':>12}{'p-value':>12}")
    for r in results:
        print(f"{r['func']:<8}{r['status']:>8}{r['chi2']:>12.3f}{r['ndf']:>8}"
              f"{r['chi2_ndf']:>12.3f}{r['prob']:>12.4f}")

def choose_best_fit(results):
    if FORCE_FIT_FUNC is not None:
        return next(r for r in results if r["func"] == FORCE_FIT_FUNC)
    good = [r for r in results if r["status"] == 0 and r["ndf"] > 0]
    return max(good, key=lambda r: r["prob"]) if good else None

def save_diagnostic_plot(h_density, results, best_func, cat):
    c = ROOT.TCanvas(f"cdiag_{cat}", "", 1100, 650)
    c.SetLogy()
    c.SetTicks(1, 1)
    c.SetLeftMargin(0.11)
    c.SetRightMargin(0.32)
    c.SetBottomMargin(0.12)
    h_density.SetStats(0)
    h_density.SetTitle(f"Background fit, {CATEGORY_LABEL[cat]} (chosen: {best_func})")
    h_density.SetLineColor(ROOT.kBlack)
    h_density.SetLineWidth(2)
    h_density.GetXaxis().SetTitle(cfg["axis_title"])
    h_density.GetYaxis().SetTitle("Events / GeV")
    h_density.Draw("E")
    leg = ROOT.TLegend(0.69, 0.50, 0.99, 0.90)
    leg.SetTextSize(0.026)
    leg.AddEntry(h_density, "Summed bkg (rebinned)", "lep")
    for r, color in zip(results, [ROOT.kRed, ROOT.kBlue, ROOT.kGreen + 2, ROOT.kMagenta + 1]):
        is_best = r["func"] == best_func
        r["f1"].SetLineColor(color)
        r["f1"].SetLineWidth(3 if is_best else 2)
        r["f1"].SetLineStyle(1 if is_best else 2)
        r["f1"].Draw("SAME")
        leg.AddEntry(r["f1"], f"{r['func']}: #chi^{{2}}/ndf={r['chi2_ndf']:.2f}, p={r['prob']:.3f}", "l")
    leg.Draw()
    out = os.path.join(DIAG_DIR, f"bkg_fit_comparison_{VARIABLE}_sel_{cat}")
    c.SaveAs(out + ".pdf")
    c.SaveAs(out + ".png")

def build_bkg_sum(cat):
    path = f"{MERGED_DIR}/sum_bkg_sel_{cat}_histo.root"
    h_raw = get_histogram(path)
    if h_raw is None:
        raise SystemExit(f"{VARIABLE} not found in {path}, run merge_histos.py first")

    n, xmin, xmax = cfg["sr_nbins"], cfg["sr_xmin"], cfg["sr_xmax"]
    h_fine = ROOT.TH1F("sum_bkg", "sum_bkg", n, xmin, xmax)
    h_fine.SetDirectory(0)
    sr_yield = integral(h_raw, xmin, xmax)
    print(f"background yield: {h_raw.Integral():.4g} (full), {sr_yield:.4g} (SR)")
    if h_raw.Integral() <= 0:
        print(f"WARNING: no background events in {cat}")
        return h_fine

    h_coarse = h_raw.Clone("h_coarse")
    h_coarse.SetDirectory(0)
    h_coarse.Rebin(cfg["bkg_rebin"])
    h_density = make_density_hist(h_coarse, f"h_density_{cat}")
    results = [fit_one_candidate(h_density, func, cat) for func in FIT_CANDIDATES]
    print_comparison_table(results, cat)
    best = choose_best_fit(results)
    print(f"chosen fit: {best['func'] if best else 'none converged'}")
    save_diagnostic_plot(h_density, results, best["func"] if best else "none", cat)

    width = h_fine.GetBinWidth(1)
    values = [max(best["f1"].Eval(h_fine.GetBinCenter(i)) * width, 0.0) if best else 0.0
              for i in range(1, n + 1)]
    if sum(values) <= 0 and sr_yield > 0:
        print("WARNING: no usable fit, using a flat background")
        values = [sr_yield / n] * n
    for i, val in enumerate(values, start=1):
        h_fine.SetBinContent(i, val)
        h_fine.SetBinError(i, val ** 0.5)
    if sr_yield > 0:
        h_fine.Scale(sr_yield / h_fine.Integral())
    else:
        print("WARNING: no simulated background in the SR, keeping the fit prediction")
    return h_fine

##########
# SIGNAL #
##########
def build_signal_hist(proc, cat):
    h_raw = get_histogram(f"{MERGED_DIR}/{proc}_sel_{cat}_histo.root")
    if h_raw is None:
        print(f"MISSING {proc} in sel_{cat}")
        return None
    h = ROOT.TH1F(proc, proc, cfg["sr_nbins"], cfg["sr_xmin"], cfg["sr_xmax"])
    h.SetDirectory(0)
    scale = BR_REF * h.GetBinWidth(1) / h_raw.GetBinWidth(1)
    for i in range(1, h.GetNbinsX() + 1):
        j = h_raw.FindBin(h.GetBinCenter(i))
        h.SetBinContent(i, max(h_raw.GetBinContent(j) * scale, 0.0))
        h.SetBinError(i, h_raw.GetBinError(j) * scale)
    return h

def sum_z_channels(signals, point):
    total = None
    for ch in CHANNELS:
        h = signals.get(sample_name(ch, *point))
        if h is None:
            continue
        if total is None:
            total = h.Clone(f"sum_{point[0]:g}_{point[1]}")
            total.SetDirectory(0)
        else:
            total.Add(h)
    return total

def draw(curves, h_bkg, cat, name):
    """curves: {(mass, ctau): histogram}"""
    for scale in ["lin", "log"]:
        c = ROOT.TCanvas(f"c_{cat}_{name}_{scale}", "", 800, 600)
        c.SetTicks(1, 1)
        c.SetLeftMargin(0.14)
        c.SetRightMargin(0.08)
        h_bkg.SetLineColor(ROOT.kBlack)
        h_bkg.SetLineWidth(2)
        h_bkg.SetStats(0)
        h_bkg.SetTitle("")
        h_bkg.GetXaxis().SetTitle(cfg["axis_title"])
        h_bkg.GetYaxis().SetTitle("Events")
        h_bkg.GetXaxis().SetTitleOffset(1.2)
        if scale == "log":
            c.SetLogy()
            h_bkg.SetMinimum(1e-6)
            h_bkg.SetMaximum(1e10)
        else:
            h_bkg.SetMinimum(0)
            h_bkg.SetMaximum(3 * max([peak(h_bkg)] + [peak(h) for h in curves.values()]))
        h_bkg.Draw("HIST")

        leg = ROOT.TLegend(0.17, 0.68 - 0.04 * (len(curves) + 1), 0.55, 0.68)
        leg.SetFillStyle(0)
        leg.SetBorderSize(0)
        leg.SetTextFont(42)
        leg.SetTextSize(0.027)
        leg.AddEntry(h_bkg, "Total background", "l")
        for point, h in curves.items():
            h.SetLineColor(point_color(point))
            h.SetLineWidth(2)
            h.Draw("HIST SAME")
            leg.AddEntry(h, point_label(point), "l")
        leg.Draw()

        latex = ROOT.TLatex()
        latex.SetNDC()
        latex.SetTextSize(0.03)
        latex.DrawLatex(0.18, 0.84, f"#bf{{#it{{#sqrt{{s}} = {energy} GeV, L = {intLumi} ab^{{-1}}}}}}")
        latex.DrawLatex(0.18, 0.79, "e^{+}e^{-} #rightarrow ZH, " + CATEGORY_LABEL[cat]
                        + ", H #rightarrow SS #rightarrow K^{+}K^{-}K^{+}K^{-}")
        latex.DrawLatex(0.18, 0.74, f"BR(H #rightarrow SS) = {BR_REF:g}")
        latex.SetTextAlign(31)
        latex.DrawLatex(0.92, 0.92, "#it{FCCAnalyses: FCC-ee Simulation (Delphes)}")
        c.RedrawAxis()
        out = os.path.join(PLOT_DIR, f"{VARIABLE}_sel_{cat}_{name}_{scale}")
        c.SaveAs(out + ".png")
        c.SaveAs(out + ".pdf")

def main():
    for folder in (OUTPUT_DIR, PLOT_DIR, DIAG_DIR):
        os.makedirs(folder, exist_ok=True)

    for cat in CATEGORIES:
        print(f"\n===== {cat} =====")
        h_bkg = build_bkg_sum(cat)
        signals = {}
        for ch, m, t in itertools.product(CHANNELS, MASSES, CTAUS):
            h = build_signal_hist(sample_name(ch, m, t), cat)
            if h is not None:
                signals[sample_name(ch, m, t)] = h
        if not signals:
            raise SystemExit(f"No signal histograms for sel_{cat}")

        path = os.path.join(OUTPUT_DIR, f"{VARIABLE}_sel_{cat}_rebinned.root")
        out = ROOT.TFile.Open(path, "RECREATE")
        out.cd()
        h_bkg.Write("sum_bkg")
        for proc, h in signals.items():
            h.Write(proc)
        out.Close()
        print(f"Written: {path} (sum_bkg + {len(signals)} signals)")

        curves = {p: sum_z_channels(signals, p) for p in SIGNAL_POINTS}
        curves = {p: h for p, h in curves.items() if h is not None}
        for point, h in curves.items():
            draw({point: h}, h_bkg, cat, sample_name("Z", *point))
        draw(curves, h_bkg, cat, "allsignals")

if __name__ == "__main__":
    main()