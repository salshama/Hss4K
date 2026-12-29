# H → SS → K⁺K⁻K⁺K⁻ at FCC-ee

Projected search for a rare Higgs decay at the Future Circular Collider electron–positron stage (FCC-ee). The signal is Higgsstrahlung at √s = 240 GeV, e⁺e⁻ → ZH, with H → SS → K⁺K⁻K⁺K⁻, where S is a light, long-lived, CP-even scalar. All main Z decays are included: ee, μμ, ττ, qq and νν.

The detector response is the IDEA concept in Delphes. The analysis uses an integrated luminosity of 10.8 ab⁻¹ and sets expected upper limits on σ(ZH) × BR(H → SS → K⁺K⁻K⁺K⁻) with the CMS Combine tool.

This project follows on from [Haa4K](https://github.com/salshama/Haa4K), which studied H → aa → K⁺K⁻K⁺K⁻ with axion-like particles (ALPs).

```mermaid
flowchart LR
    ee["e⁺e⁻ (240 GeV)"] --> Z["Z"]
    ee --> H["H (125 GeV)"]
    Z --> Zd["ee, μμ, ττ, qq, νν"]
    H --> S1["S (CP-even)"]
    H --> S2["S (CP-even)"]
    S1 --> K1["K⁺K⁻ (displaced)"]
    S2 --> K2["K⁺K⁻ (displaced)"]
```

## Why a scalar instead of an ALP?

The reason is the CP symmetry of the decay to two kaons.

A spin-0 particle that decays to K⁺K⁻ gives a kaon pair with orbital angular momentum L = 0. For this pair:

- P = (−1)ᴸ = +1. The two negative intrinsic parities of the kaons cancel.
- C = (−1)ᴸ = +1
- CP = +1, so the kaon pair is **CP-even**

| | ALP a (Haa4K) | Scalar S (this project) |
| --- | --- | --- |
| Spin-parity | 0⁻ (pseudoscalar) | 0⁺ (scalar) |
| CP of the particle | −1 (CP-odd) | +1 (CP-even) |
| CP of the K⁺K⁻ pair | +1 | +1 |
| Decay to K⁺K⁻ | Violates CP | Conserves CP |

A CP-odd ALP with CP-conserving couplings therefore cannot decay to K⁺K⁻. Its lightest hadronic decays are three-body, such as a → πππ. In Haa4K, a → K⁺K⁻ is a simplified benchmark that would need CP violation. A CP-even scalar can decay to K⁺K⁻ without it.

The Higgs decay itself is not the problem. Two identical spin-0 particles from a Higgs decay form a CP-even state whether each one is CP-odd or CP-even, so both H → aa and H → SS are allowed for the CP-even Standard Model Higgs boson.

Spin-0 particles decay isotropically, so S and a have the same decay kinematics at the same mass and lifetime. This analysis does not measure the CP of the new particle. The scalar makes the signal model consistent with the final state.

BR(S → K⁺K⁻) = 1 is assumed in the simulation. This is a benchmark choice, not a prediction of a specific model.

## Differences from Haa4K

| | Haa4K | Hss4K |
| --- | --- | --- |
| Signal | H → aa → 4K | H → SS → 4K |
| New particle | CP-odd ALP | CP-even scalar |
| Z decays | ee, μμ | ee, μμ, ττ, qq, νν |
| Signal generation | MadGraph + Pythia 8 | Pythia 8 only |
| Signal cross section | From MadGraph | σ(ZH) × BR(Z), with σ(ZH) = 0.201868 pb |
| Signal regions | One | `ll`, `nunu`, `qq`, `tautau`, and all combined |
| Limit on | σ × BR(H → aa → 4K), with Z → ℓℓ | σ(ZH) × BR(H → SS → 4K), summed over Z decays |

## Samples

- **Signal:** 180 private samples with 500 000 events each: 5 Z decays × 9 masses × 4 lifetimes.
  - m_S = 1, 1.5, 5, 10, 20, 30, 40, 50 and 60 GeV. All are above the K⁺K⁻ threshold, 2m_K ≈ 0.987 GeV.
  - cτ = 1 mm, 10 mm, 1 m and 2 m
- **Background:** 70 Standard Model samples from the FCC-ee Winter 2023 campaign.

Signal names follow `p8_ee_<Z decay>H_HSS_m<mass>_ecm240_ctau<lifetime>`, for example `p8_ee_qqH_HSS_m10p0_ecm240_ctau1mm`.

## Event selection

Each event must have exactly four charged kaon candidates (mass 0.4–0.6 GeV, p_T > 1 GeV) with total charge zero. They are paired into two scalar candidates by choosing opposite-charge pairs with the smallest mass difference. The Higgs candidate is the sum of the four kaons.

The rest of the event decides the final state. The categories do not overlap.

| Category | Requirement |
| --- | --- |
| `ll` | Exactly two opposite-charge electrons or muons of the same flavour |
| `nunu` | No other charged particles |
| `qq` | At least 7 other charged particles, total charge zero |
| `tautau` | 2 to 6 other charged particles, total charge zero |

Each category also has an `_mH` version that requires a four-kaon mass above 120 GeV.

## Workflow

```mermaid
flowchart TD
    A["event_simulation.py<br/>Pythia 8 + Delphes"] --> B["analysis_stage1.py<br/>signal"]
    W["Winter 2023<br/>backgrounds"] --> C["analysis_stage2.py<br/>background"]
    B --> D["analysis_final.py<br/>histograms, 10.8 ab⁻¹"]
    C --> D
    D --> E["analysis_plots.py<br/>stacked plots"]
    D --> F["merge_histos.py<br/>sum backgrounds"]
    F --> G["fit_histos.py<br/>fit background"]
    G --> I["make_datacards.py<br/>datacards + Combine"]
    I --> J["get_limits.py<br/>limit plots"]
```

## Scripts

### Generation

| File | What it does |
| --- | --- |
| `setup_local.sh` | Loads Key4hep and the local k4SimDelphes install. |
| `delphes/card_IDEA.tcl` | Delphes card for the IDEA detector concept. |
| `delphes/edm4hep_output_config.tcl` | Sets which collections are written to the EDM4hep output. |
| `python/signal_process_name.py` | Defines the Z decays, masses, lifetimes and sample names in one place. Also sets `BR_REF`, the branching ratio used to scale the signal for Combine. |
| `python/event_simulation.py` | Writes a Pythia card for each signal point and runs Pythia and Delphes on HTCondor or in tmux. |

### Selection and plots

| File | What it does |
| --- | --- |
| `python/analysis_job.py` | Submits stage 1, stage 2 or the final step. Inputs larger than 420 GB are split into several jobs. |
| `analysis/analysis_stage1.py` | Event selection and reconstruction for the signal. |
| `analysis/analysis_stage2.py` | The same selection for the backgrounds. |
| `analysis/functions.h` | C++ helper functions used in the selection. |
| `analysis/analysis_final.py` | Applies the category cuts, fills the histograms and scales them to 10.8 ab⁻¹. Also holds the signal cross sections. |
| `analysis/analysis_plots.py` | Draws the stacked signal and background histograms and copies them to the web page (`webdir`). |

### Limits

| File | What it does |
| --- | --- |
| `python/merge_histos.py` | Sums all backgrounds into one `sum_bkg` file per cut and copies each signal. Reports missing files. |
| `python/fit_histos.py` | Fits the background four-kaon mass between 100 and 130 GeV in each category, picks the best of several functions, and writes the 120–130 GeV histograms for Combine. |
| `python/make_datacards.py` | Writes one datacard per mass, lifetime and category, plus a combined card. With `--run`, it runs Combine on several points at once (`N_PARALLEL`) and skips points that are already finished. |
| `python/get_limits.py` | Reads the Combine output, draws the expected limits against m_S, and writes a summary table. |
| `python/plot_parameter_space.py` | Estimates how many events have both scalars decaying within a 2 m radius, before any selection. This is not a limit. |

The limits are expected limits at 95% CL, calculated with the Combine method `AsymptoticLimits`. The fit uses the four-kaon mass between 120 and 130 GeV. Each mass and lifetime has its own signal sample and its own limit.

In Combine, r = 1 corresponds to BR(H → SS) = 10⁻⁴ (`BR_REF`). `get_limits.py` converts the result back to σ × BR.

## How to run

Generate the signal and run stage 1:

```bash
source setup_local.sh
python3 python/event_simulation.py
python3 python/analysis_job.py stage1
```

Run the backgrounds and make the histograms. Wait for each set of jobs to finish before starting the next:

```bash
source /path/to/FCCAnalyses/setup.sh
python3 python/analysis_job.py stage2
python3 python/analysis_job.py final
(cd analysis && fccanalysis plots analysis_plots.py)
```

To run only some processes, add their names:

```bash
python3 python/analysis_job.py stage2 p8_ee_WW_ecm240
```

Prepare the limits:

```bash
python python/merge_histos.py
python python/fit_histos.py
python python/make_datacards.py
```

Run Combine in a separate terminal, so its environment does not mix with FCCAnalyses:

```bash
source /cvmfs/cms.cern.ch/cmsset_default.sh
cd /path/to/CMSSW_14_1_0_pre4/src && cmsenv
cd /path/to/Hss4K
python3 python/make_datacards.py --run
```

If the run is interrupted, start it again with the same command. Finished points are skipped. Writing the datacards again makes Combine recalculate everything.

Draw the limits in the analysis terminal:

```bash
python3 python/get_limits.py
```

## Requirements

- Key4hep `2024-10-03` with Pythia 8 and k4SimDelphes
- FCCAnalyses
- ROOT, NumPy and Matplotlib (`mplhep` is optional)
- CMS Combine in `CMSSW_14_1_0_pre4`
- HTCondor or tmux

Paths in the scripts point to the working directory on the KIT storage system. Event files, histograms and Combine workspaces are not stored in this repository.