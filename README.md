# interADMFoam-case

interADMFoam coupleds Anaerobic Digestion Model No.1 with multiphase OpenFOAM simulations. It is developed from the Coupled Hydrodynamics and Anaerobic Digestion (CHAD) framework for OpenFOAM v2206. This repository contains the running cases, data and the corresponding dataprocessing python scripts for the OpenFOAM solver interADMFoam. The running cases and data are licensed under [MIT + NO CLAUDE License (`MITNC-1.0`)](https://github.com/the-shop/mitnc#mit--no-claude-license-mitnc-10).

<!-- ## `./solver/` - OpenFOAM solver

The `solver/` directory is reserved for the actual interADMFoam implementation, including the OpenFOAM source code and build configuration. In this checkout, solver source and build files have not yet been published, so the application cannot be compiled from this directory alone.

Once populated, the directory should follow the normal OpenFOAM application layout, with a source entry point and `Make/files` and `Make/options` configuration for `wmake`.

## `./runs/` - runnable case studies

The `runs/` directory is for complete OpenFOAM case studies that can be run directly. Each case should contain the mesh, fields, and `constant/`, `system/`, and time-directory inputs required by the compiled solver, together with an `Allrun` script when automation is available.

The intended workflow is:

```bash
# Compile interADMFoam after its source and build files are in ./solver/
cd solver
wmake

# Enter a complete case and run it
cd ../runs/<case-name>
./Allrun
```

The directory is currently empty in this checkout; no runnable case inputs or `Allrun` scripts are published yet. -->

## `./data/` - manuscript supplementary data

The `data/` directory contains the processed simulation outputs used to reproduce the manuscript figures and Table 1. It also includes `Table1_case_metrics.py`, a pandas script for calculating the table metrics.

The archive is organized into:

<!-- - **Figure 1:** ADM1 and CHAD/ADMFoam benchmark trajectories.
- **Figure 2:** liquid-volume-fraction profiles for the single-bubble benchmark.
- **Figure 3:** methane-concentration profiles for the chemical-transport benchmark.
- **Figure 4:** inflow and no-inflow ADM1 benchmark trajectories.
- **Figure 5:** batch and CSTR case-study outputs for layered and mixed initial conditions. -->

| Files | Manuscript | Description |
|---|---|---|
| `Figure1_benchmark_Rosen.csv` | Fig. 1 | Reference ADM1 solution, MATLAB implementation of Rosén et al. (2006), 0–200 d (Fig. 1 shows 0–10 d) |
| `Figure1_benchmark_CHAD.csv` | Fig. 1 | Reference solution, CHAD framework (Kumar et al., 2024) |
| `Figure1_benchmark_ADMFoam.csv` | Fig. 1 | ADMFoam (this work) |
| `Figure2_profile_Alpha_interADMFoam_t_*.csv`, `Figure2_profile_Alpha_interCondensatingEvaporatingFoam_t_*.csv` | Fig. 2 (d)–(f) | Single-bubble benchmark, interADMFoam vs interCondensatingEvaporatingFoam: liquid volume fraction field (`alpha.liquid`); the curves in Fig. 2 are averages over x at each y |
| `Figure3_profile_Sch4_interADMFoam_noCST_t_*.csv` (without CST; column `Sch4.Alpha_test`), `Figure3_profile_Sch4_interADMFoam_CST_t_*.csv` (with CST; column `Sch4`) | Fig. 3 (d)–(f) | Chemical transport benchmark: S_ch4 field; the curves in Fig. 3 are averages over x at each y |
| `Figure4_benchmark_interADMFoam_*.csv` | Fig. 4 | interADMFoam (this work); `inflow` = CSTR, `noInflow` = batch reactor |
| `Figure4_benchmark_Rosen_*.csv` | Fig. 4 | ADM1 reference solution of Rosén et al. (2006); `inflow` = CSTR, `noInflow` = batch reactor |
| `Figure5_{batch,cstr}_{case}.csv` | Fig. 5, Table 1, Figs. S3–S4 | Case study, 0–600 s, domain-averaged values |
| `Table1_case_metrics.py` | Table 1 | Python script (pandas) that computes Table 1 from the `Figure5_*.csv` files in this folder: `python3 Table1_case_metrics.py` |

Case-study file suffixes (initial condition, gas transfer scaling coefficient C_gt):

| Suffix | Initial condition | C_gt |
|---|---|---|
| `layeredNoBubbles` | Layered | 0 |
| `layeredLessBubbles` | Layered | 0.1 |
| `layered` | Layered | 1.0 |
| `mixedNoBubbles` | Mixed | 0 |
| `mixed` | Mixed | 1.0 |

`Figure2_profile_*` and `Figure3_profile_*` files hold the cell values of the 2D field (257 × 258 cells); column `Points:1` is the y coordinate.
Fig. 2 (d)–(f) were plotted at every second y level; computing the curves from all y levels gives the same profiles, with a slightly higher peak of Δα_liquid at t = 0.5 s (0.10 instead of 0.08).
