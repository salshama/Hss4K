#!/usr/bin/env python3
"""
python make_datacards.py         writes the datacards
python make_datacards.py --run   runs text2workspace.py and combine
"""

import argparse
import itertools
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_DIR = "/ceph/salshamaily/hss4K_FCCee/"
sys.path.insert(0, BASE_DIR + "python")
from signal_process_name import sample_name, CHANNELS, MASSES, CTAUS, BR_REF

VARIABLE   = "RecoHiggs_mass"
CATEGORIES = ["ll", "nunu", "qq", "tautau"]
REGIONS    = {"combined": CATEGORIES, **{c: [c] for c in CATEGORIES}}
SHAPES     = {c: BASE_DIR + f"combine/ready_samples/122026/{VARIABLE}_sel_{c}_rebinned.root" for c in CATEGORIES}
OUTDIR     = BASE_DIR + "combine/datacards/122026"
BKG        = "sum_bkg"
N_PARALLEL = 8   # fits running at the same time

COMBINE_MODES = {
    "expectsignal": ["-t", "-1", "--expectSignal=1"],
    "blind":        ["--run", "blind", "--rAbsAcc", "0.000001"],
}

# >>> "expectsignal" or "blind" <<<
COMBINE_MODE = "blind"

def card_dir(region, mass, ctau):
    return os.path.join(OUTDIR, region, sample_name("Z", mass, ctau))

def load_yields():
    import ROOT
    ROOT.gROOT.SetBatch(True)
    yields = {}
    for cat, path in SHAPES.items():
        if not os.path.isfile(path):
            raise SystemExit(f"Missing {path}, run fit_histos.py first")
        tf = ROOT.TFile.Open(path)
        yields[cat] = {k.GetName(): tf.Get(k.GetName()).Integral() for k in tf.GetListOfKeys()}
        tf.Close()
        print(f"{cat:<8} background in SR: {yields[cat].get(BKG, 0.0):.4g}")
    return yields

def write_datacard(path, cats, mass, ctau, yields):
    columns, used = [], []
    for cat in cats:
        signals = [(sample_name(ch, mass, ctau), -i) for i, ch in enumerate(CHANNELS)
                   if yields[cat].get(sample_name(ch, mass, ctau), 0.0) > 0]
        if not signals or yields[cat].get(BKG, 0.0) <= 0:
            continue
        used.append(cat)
        columns += [(cat, name, pid) for name, pid in signals] + [(cat, BKG, 1)]
    if not used:
        return False

    line = "-" * 80
    card = [
        f"# r = 1 corresponds to BR(H->SS) = {BR_REF:g}",
        "imax * number of bins",
        "jmax * number of processes minus 1",
        "kmax * number of nuisance parameters",
        line,
    ]
    for cat in used:
        card.append(f"shapes data_obs {cat} {SHAPES[cat]} {BKG}")
        card.append(f"shapes * {cat} {SHAPES[cat]} $PROCESS")
    card += [
        line,
        "bin " + " ".join(used),
        "observation " + " ".join("-1" for _ in used),
        line,
        "bin " + " ".join(c[0] for c in columns),
        "process " + " ".join(c[1] for c in columns),
        "process " + " ".join(str(c[2]) for c in columns),
        "rate " + " ".join("-1" for _ in columns),
        line,
    ]
    card += [f"scale_{cat} rateParam {cat} {BKG} 1.0 [0,20]" for cat in used]
    card.append("* autoMCStats 1 1")
    with open(path, "w") as fh:
        fh.write("\n".join(card) + "\n")
    return True

def write_all():
    yields = load_yields()
    for region, cats in REGIONS.items():
        n = 0
        for mass, ctau in itertools.product(MASSES, CTAUS):
            folder = card_dir(region, mass, ctau)
            os.makedirs(folder, exist_ok=True)
            if write_datacard(os.path.join(folder, "datacard.txt"), cats, mass, ctau, yields):
                n += 1
            else:
                print(f"skip {region} {sample_name('Z', mass, ctau)}: no signal or no background")
        print(f"{region:<8} {n} datacards")
    print(f"\nThen: python {os.path.basename(sys.argv[0])} --run")

def run_combine(folder):
    with open(os.path.join(folder, "result.txt"), "w") as result:
        for cmd in (["text2workspace.py", "datacard.txt", "-o", "ws.root"],
                    ["combine", "-M", "AsymptoticLimits", "ws.root"] + COMBINE_MODES[COMBINE_MODE]):
            result.flush()
            if subprocess.run(cmd, cwd=folder, stdout=result, stderr=subprocess.STDOUT).returncode:
                return False
    return True

def is_done(folder):
    """True if Combine already finished for the current datacard."""
    card, result = (os.path.join(folder, f) for f in ("datacard.txt", "result.txt"))
    if not os.path.isfile(result) or os.path.getmtime(result) < os.path.getmtime(card):
        return False
    with open(result) as fh:
        return "Expected 97.5%" in fh.read()

def run_all():
    if not shutil.which("text2workspace.py") or not shutil.which("combine"):
        raise SystemExit("Load the Combine environment first")
    points      = [p for p in itertools.product(REGIONS, MASSES, CTAUS)
              if os.path.isfile(os.path.join(card_dir(*p), "datacard.txt"))]
    todo        = [p for p in points if not is_done(card_dir(*p))]
    print(f"{len(points) - len(todo)} already done, {len(todo)} to run, {N_PARALLEL} at a time", flush=True)
    failed      = []
    with ThreadPoolExecutor(N_PARALLEL) as pool:
        jobs    = {pool.submit(run_combine, card_dir(*p)): p for p in todo}
        for i, job in enumerate(as_completed(jobs), start=1):
            region, mass, ctau = jobs[job]
            ok = job.result()
            print(f"{'ok    ' if ok else 'FAILED'} {region:<8} mS={mass:g} ctau={ctau}  ({i}/{len(todo)})", flush=True)
            if not ok:
                failed.append(card_dir(region, mass, ctau))
    print(f"\nFailed: {len(failed)}")
    for folder in failed:
        print(f"    {folder}/result.txt")

if __name__ == "__main__":
    parser  = argparse.ArgumentParser()
    parser.add_argument("--run", action="store_true", help="run text2workspace.py and combine")
    run_all() if parser.parse_args().run else write_all()