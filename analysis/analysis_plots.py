import os
import ROOT
import sys
import colorsys
import atexit
import importlib.util
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
from signal_process_name import sample_name, CHANNELS, MASSES, CTAUS

# Load the final-selection file, so histograms, cuts, paths and lumi stay in sync with it
_spec = importlib.util.spec_from_file_location("analysis_final", os.path.join(HERE, "analysis_final.py"))
final = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(final)

# global parameters
intLumi	= final.intLumi #pb^-1

###If scaleSig=0 or scaleBack=0, we don't apply any additional scaling, on top of the normalization to cross section and integrated luminosity, as defined in finalSel.py
###If scaleSig or scaleBack is not defined, plots will be normalized to 1
# scaleSig		= 0.
# scaleBack		= 0.
inputDir = os.path.join(final.outputDir, "")
# new plots are also copied here with the same subfolders as in outdir
webdir = "/web/salshamaily/public_html/hss4K_FCCee/all_samples_122026/"

MASS_RANGE = "low"      # "low" (mS <= 10 GeV) or "high" (mS > 10 GeV)
CTAU_RANGE = "short"    # "short" (1mm, 10mm) or "long" (1m, 2m)

IN_MASS_RANGE = {
    "low":  lambda m: m <= 10,
    "high": lambda m: m > 10,
}
CTAU_GROUPS = {
    "short": ["1mm", "10mm"],
    "long":  ["1m", "2m"],
}
SELECTED_CTAUS = CTAU_GROUPS[CTAU_RANGE]
_missing = [c for c in SELECTED_CTAUS if c not in CTAUS]
if _missing:
    raise ValueError(f"{_missing} not found in CTAUS={list(CTAUS)}")

ana_tex = r"e^{+}e^{-} #rightarrow ZH, Z #rightarrow f#bar{f}, H #rightarrow SS #rightarrow K^{+}K^{-}K^{+}K^{-}"

# all plots go here
outdir = "/ceph/salshamaily/hss4K_FCCee/analysis/plots_output/122026/"
os.makedirs(outdir, exist_ok=True)

TAG = f"{MASS_RANGE}mass_{CTAU_RANGE}ctau"

def _list_pdfs():
    found = {}
    for folder, _, files in os.walk(outdir):
        for name in files:
            if name.endswith(".pdf"):
                path = os.path.join(folder, name)
                found[path] = os.stat(path).st_mtime_ns
    return found

_before = _list_pdfs()

def _copy_to_web(path):
    dest = os.path.join(webdir, os.path.relpath(path, outdir))
    folder = os.path.dirname(dest)
    os.makedirs(folder, exist_ok=True)
    for page in ("index.php", "viewer.php"):
        src = os.path.join(webdir, page)
        if os.path.isfile(src) and not os.path.isfile(os.path.join(folder, page)):
            shutil.copyfile(src, os.path.join(folder, page))
    shutil.copyfile(path, dest)

def _tag_new_plots():
    # runs when fccanalysis exits: renames the new plots and copies them to the web page
    new_plots = []
    for path, mtime in _list_pdfs().items():
        if _before.get(path) != mtime:
            tagged = f"{path[:-4]}_{TAG}.pdf"
            os.replace(path, tagged)
            new_plots.append(tagged)
    if not os.path.isdir(webdir):
        print(f"Not copied, folder not found: {webdir}")
        return
    for path in new_plots:
        _copy_to_web(path)
    print(f"Copied {len(new_plots)} plots to {webdir}")

atexit.register(_tag_new_plots)

delphesVersion	= '3.4.2'
energy			= 240
collider 		= 'FCC-ee'
outputdir		= outdir
formats			= ['pdf']
yaxis			= ['log']
stacksig		= ['nostack']
stackbkg		= ['stack']
legendCoord		= [0.62,0.50,0.96,0.88]
# plotStatUnc	= True
splitLeg		= True

# one plot per histogram defined in the final selection
variables = list(final.histoList)

##############
# SELECTIONS #
##############

selections = {}
selections['HSS'] = list(final.cutList)

channel_labels = {
    "all":    "all Z channels",
    "ll":     "Z #rightarrow l^{+}l^{-}",
    "nunu":   "Z #rightarrow #nu#bar{#nu}",
    "qq":     "Z #rightarrow q#bar{q}",
    "tautau": "Z #rightarrow #tau^{+}#tau^{-}",
}

extralabel = {}
for sel in selections['HSS']:
    channel = sel.replace("sel_", "").replace("_mH", "")
    label = channel_labels.get(channel, channel)
    if sel.endswith("_mH"):
        label += ", m_{H} > 120 GeV"
    extralabel[sel] = label

##########
# SIGNAL #
##########

def _lighten(hex_color, amount=0.45):
    rgb = [int(hex_color[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{int(c + (255 - c) * amount):02x}" for c in rgb)

def _hex_from_hls(h_deg, l, s=0.65):
    h = (h_deg % 360) / 360.0
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return f"#{int(round(r*255)):02x}{int(round(g*255)):02x}{int(round(b*255)):02x}"

# one colour per mass point, lightest to heaviest
SIGNAL_COLOR_HEX = [
    "#e6194b", "#f58231", "#bfa100", "#3cb44b", "#17a2b8",
    "#4363d8", "#911eb4", "#f032e6", "#9a6324",
]

colors	= {}
legend	= {}
plots	= {}

plots['HSS'] = {'signal': {}, 'backgrounds': {}}

# one colour per mass: full shade for the first lifetime, lighter for the second
for i, m in enumerate(sorted(MASSES, key=float)):
    if not IN_MASS_RANGE[MASS_RANGE](float(m)):
        continue
    for j, ctau in enumerate(SELECTED_CTAUS):
        key = f"ZH_HSS_m{m}_ctau{ctau}".replace(".", "p")
        base = SIGNAL_COLOR_HEX[i % len(SIGNAL_COLOR_HEX)]
        plots['HSS']['signal'][key] = [sample_name(ch, m, ctau) for ch in CHANNELS]
        colors[key] = ROOT.TColor.GetColor(base if j == 0 else _lighten(base))
        legend[key] = f"m_{{S}} = {float(m):g} GeV, {ctau}"

##############
# BACKGROUND #
##############

zh_prefixes = ["tautauH", "nunuH", "eeH", "mumuH", "bbH", "ccH", "ssH", "qqH"]
zh_hdecays  = ["Htautau", "Hbb", "Hcc", "Hss", "Hgg", "HWW", "HZZ"]

bkg_groups = {
    "WW":  ["p8_ee_WW_ecm240"],
    "ZZ":  ["p8_ee_ZZ_ecm240"],
    "Zqq": ["p8_ee_Zqq_ecm240"],
    "Zll": ["wzp6_ee_ee_Mee_30_150_ecm240",
            "wzp6_ee_mumu_ecm240",
            "wzp6_ee_tautau_ecm240"],
    "EW":  ["wzp6_egamma_eZ_Zmumu_ecm240", "wzp6_egamma_eZ_Zee_ecm240",
            "wzp6_gammae_eZ_Zmumu_ecm240", "wzp6_gammae_eZ_Zee_ecm240",
            "wzp6_gaga_tautau_60_ecm240", "wzp6_gaga_mumu_60_ecm240",
            "wzp6_gaga_ee_60_ecm240",
            "wzp6_ee_nuenueZ_ecm240"],
    "ZH_other": [f"wzp6_ee_{prefix}_{hdecay}_ecm240"
                 for prefix in zh_prefixes
                 for hdecay in zh_hdecays],
}

bkg_legend_labels = {
    "WW":       "WW",
    "ZZ":       "ZZ",
    "Zqq":      "Z #rightarrow q#bar{q}",
    "Zll":      "Z #rightarrow l^{+}l^{-}",
    "EW":       "e#gamma, #gamma#gamma, #nu_{e}#bar{#nu}_{e}Z",
    "ZH_other": "ZH (SM decays)",
}

BKG_GREY_LMIN = 0.20
BKG_GREY_LMAX = 0.85

def bkg_color_hex(index, n_total):
    lightness = BKG_GREY_LMIN + (BKG_GREY_LMAX - BKG_GREY_LMIN) * (index / (n_total - 1)) \
        if n_total > 1 else 0.5
    return _hex_from_hls(0, lightness, s=0.0)

plots['HSS']['backgrounds'] = bkg_groups
for i, key in enumerate(bkg_groups):
    colors[key] = ROOT.TColor.GetColor(bkg_color_hex(i, len(bkg_groups)))
    legend[key] = bkg_legend_labels[key]