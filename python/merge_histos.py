#!/usr/bin/env python3
"""
For every cut: sums all backgrounds into sum_bkg and copies each signal
"""

import os
import runpy
import sys
import ROOT

BASE_DIR = "/ceph/salshamaily/hss4K_FCCee/"
sys.path.insert(0, BASE_DIR + "python")
from signal_process_name import signal_names

ROOT.gROOT.SetBatch(True)

final = runpy.run_path(BASE_DIR + "analysis/analysis_final.py")

DIRECTORY        = final["outputDir"]
OUTPUT_DIRECTORY = BASE_DIR + "merged_samples/122026"
CUTS             = list(final["cutList"])
VARIABLES        = [h["name"] for h in final["histoList"].values()]
SIGNALS          = signal_names()
BACKGROUNDS      = [p for p in final["processList"] if p not in SIGNALS]

def sum_histograms(processes, cut):
    """Returns {variable: summed histogram} and the processes without a file"""
    total, missing = {}, []
    for proc in processes:
        path = f"{DIRECTORY}/{proc}_{cut}_histo.root"
        tf = ROOT.TFile.Open(path, "READ") if os.path.isfile(path) else None
        if not tf or tf.IsZombie():
            missing.append(proc)
            continue
        for var in VARIABLES:
            h = tf.Get(var)
            if not h:
                continue
            if var in total:
                total[var].Add(h)
            else:
                total[var] = h.Clone(var)
                total[var].SetDirectory(0)
        tf.Close()
    return total, missing

def write_merged_sample(out_name, processes, cut):
    total, missing = sum_histograms(processes, cut)
    if total:
        out = ROOT.TFile.Open(f"{OUTPUT_DIRECTORY}/{out_name}_{cut}_histo.root", "RECREATE")
        out.cd()
        for h in total.values():
            h.Write()
        out.Close()
    return missing

def main():
    os.makedirs(OUTPUT_DIRECTORY, exist_ok=True)
    print(f"input:  {DIRECTORY}\noutput: {OUTPUT_DIRECTORY}")
    print(f"{len(BACKGROUNDS)} backgrounds, {len(SIGNALS)} signals, "
          f"{len(CUTS)} cuts, {len(VARIABLES)} variables")
    for cut in CUTS:
        missing = write_merged_sample("sum_bkg", BACKGROUNDS, cut)
        for proc in SIGNALS:
            missing += write_merged_sample(proc, [proc], cut)
        print(f"Done: {cut}, missing files: {len(missing)}")
        for proc in missing:
            print(f"    MISSING {proc}")

if __name__ == "__main__":
    main()