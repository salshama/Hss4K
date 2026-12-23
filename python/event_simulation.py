#!/usr/bin/env python3
"""
Generate e+ e- -> Z H, H -> S S, S -> K+ K- with Pythia and Delphes.

Z channels: ee, mumu, tautau, qq, nunu
Masses: 1.0 to 60.0 GeV
Lifetimes: 1 mm, 10 mm, 1 m, 2 m
"""

import itertools
import os
import subprocess
import time

METHOD = "condor"          # "tmux" or "condor"
DRY_RUN = False             # True: write cards and job scripts only
MAX_TMUX_JOBS = 8

CONDOR_WALLTIME_S = 86400
CONDOR_MEMORY_MB = 16384
ACCOUNTING_GROUP = "cms.higgs"

base_dir = "/ceph/salshamaily/hss4K_FCCee/"
generation_dir = base_dir + "generation/"
delphes_dir = base_dir + "delphes/"
condor_dir = base_dir + "HTCondor/"
local_setup = base_dir + "setup_local.sh"
delphes_tcl = delphes_dir + "card_IDEA.tcl"
edm4hep_cfg = delphes_dir + "edm4hep_output_config.tcl"

nevents         = 500000
HBAR_C_GEV_MM   = 1.973269804e-13

# S -> K+ K- requires mS > 2 mK, about 0.987 GeV.
masses = [1.0, 1.5, 5.0, 10.0, 20.0, 30.0, 40.0, 50.0, 60.0]
ctaus_mm = [1.0, 10.0, 1000.0, 2000.0]

# 23:onIfAny values. onIfAny also matches the antiparticles.
z_channels = {
    "ee": "11",
    "mumu": "13",
    "tautau": "15",
    "qq": "1 2 3 4 5",
    "nunu": "12 14 16",
}

samples = list(itertools.product(z_channels, masses, ctaus_mm))


def format_ctau(ctau_mm):
    if ctau_mm >= 1000.0 and ctau_mm % 1000.0 == 0:
        return f"{int(ctau_mm // 1000)}m"
    if ctau_mm == int(ctau_mm):
        return f"{int(ctau_mm)}mm"
    return f"{ctau_mm}".replace(".", "p") + "mm"

def point_tag(channel, ma, ctau_mm):
    mass = f"{ma}".replace(".", "p")
    return f"p8_ee_{channel}H_HSS_m{mass}_ecm240_ctau{format_ctau(ctau_mm)}"


def write_pythia_card(channel, ma, ctau_mm, seed, path):
    width = HBAR_C_GEV_MM / ctau_mm
    content = f"""Random:setSeed = on
Random:seed = {seed}
Main:numberOfEvents = {nevents}
Main:timesAllowErrors = 10

Init:showChangedSettings = on
Init:showChangedParticleData = on
Next:numberCount = 10000
Next:numberShowProcess = 1
Next:numberShowEvent = 1

Beams:idA = 11
Beams:idB = -11
Beams:eCM = 240
Beams:allowMomentumSpread = off
Beams:allowVertexSpread = on
Beams:sigmaVertexX = 9.70e-3
Beams:sigmaVertexY = 25.5E-6
Beams:sigmaVertexZ = 0.64

HiggsSM:ffbar2HZ = on
PartonLevel:ISR = on
PartonLevel:FSR = on

25:m0 = 125.0
25:oneChannel = 1 1.000 100 9000006 9000006

23:onMode = off
23:onIfAny = {z_channels[channel]}

9000006:all = S void 1 0 0 {ma} {width:.6e} 0 0 {ctau_mm:.6g}
9000006:tauCalc = off
9000006:isResonance = off
9000006:oneChannel = 1 1.000 0 321 -321
9000006:mayDecay = on

321:mayDecay = off
ParticleDecays:limitTau0 = on
ParticleDecays:tau0Max = 10000
"""
    with open(path, "w") as fh:
        fh.write(content)
    return path


def write_job_script(path, pythia_card, out_dir):
    script = f"""#!/bin/bash
set -o pipefail
source {local_setup}
cd {base_dir}
if [ ! -f "{delphes_tcl}" ] || [ ! -f "{edm4hep_cfg}" ]; then
    echo "[ERROR] missing Delphes card" >&2
    exit 1
fi
rm -f {out_dir}events.root
DelphesPythia8_EDM4HEP {delphes_tcl} {edm4hep_cfg} {pythia_card} {out_dir}events.root > {out_dir}run.log 2>&1
rc=$?
echo "=== Done (exit code $rc) ==="
exit $rc
"""
    with open(path, "w") as fh:
        fh.write(script)
    os.chmod(path, 0o755)
    return path


def write_condor_sub(job_dir, script):
    cfg = f"""universe = vanilla
accounting_group = {ACCOUNTING_GROUP}
executable = {script}
log = {job_dir}condor.log
output = {job_dir}condor.out
error = {job_dir}condor.err
+RequestWalltime = "{CONDOR_WALLTIME_S}"
request_memory = {CONDOR_MEMORY_MB} MB
request_cpus = 1
requirements = (TARGET.ProvidesCPU && TARGET.ProvidesEKPResources)
should_transfer_files = IF_NEEDED
when_to_transfer_output = ON_EXIT
queue 1
"""
    path = job_dir + "job_submit.cfg"
    with open(path, "w") as fh:
        fh.write(cfg)
    return path


def n_tmux_jobs():
    result = subprocess.run(["tmux", "ls"], capture_output=True, text=True)
    return sum(1 for line in result.stdout.splitlines() if line.startswith("p8_"))


def tmux_session_exists(name):
    return subprocess.run(
        ["tmux", "has-session", "-t", name], capture_output=True
    ).returncode == 0


def launch_tmux(session, script):
    while n_tmux_jobs() >= MAX_TMUX_JOBS:
        time.sleep(60)
    subprocess.run(["tmux", "new-session", "-d", "-s", session, "bash", script])


def main():
    if METHOD not in ("tmux", "condor"):
        raise ValueError(f"METHOD must be 'tmux' or 'condor', got {METHOD!r}")

    print(f"Method: {METHOD} | dry run: {DRY_RUN} | points: {len(samples)}")

    launched = 0
    for index, (channel, ma, ctau_mm) in enumerate(samples, start=1):
        tag = point_tag(channel, ma, ctau_mm)
        gen_dir = generation_dir + tag + "/"
        out_dir = delphes_dir + tag + "/"
        job_dir = condor_dir + tag + "/"
        seed = 1000 + index

        os.makedirs(gen_dir, exist_ok=True)
        os.makedirs(out_dir, exist_ok=True)
        os.makedirs(job_dir, exist_ok=True)

        card = write_pythia_card(
            channel, ma, ctau_mm, seed, gen_dir + "pythia.cmd"
        )
        script = write_job_script(job_dir + "run.sh", card, out_dir)

        if DRY_RUN:
            print(f"[{tag}] DRY RUN: {card}")
            continue

        if METHOD == "tmux":
            if tmux_session_exists(tag):
                print(f"[{tag}] tmux session already running, skipping")
                continue
            launch_tmux(tag, script)
        else:
            subprocess.run(["condor_submit", write_condor_sub(job_dir, script)], check=True)

        launched += 1
        print(f"[{tag}] launched, seed={seed}, ctau={ctau_mm:g} mm")

    print(f"\nLaunched: {launched}")


if __name__ == "__main__":
    main()