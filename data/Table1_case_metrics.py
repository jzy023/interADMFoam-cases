"""Reproduce Table 1: methane generation rate RG_ch4 in the interADMFoam case study.

Reads the case-study files Figure5_{batch,cstr}_{case}.csv from the directory
this script is in, so it can be run from anywhere:

    python3 Table1_case_metrics.py

Requires: Python >= 3.8, pandas.

RG_ch4 is averaged over the last AVG_WINDOW seconds of the run (t = 570-600 s)
to suppress time-step noise, and converted from per second to per day.
Metrics per reactor type (L = layered, M = mixed, C = C_gt):

  Delta(case)        = RG(case) / RG(same initial condition, C = 0) - 1
  strat_loss(C)      = 1 - RG_L(C) / RG_M(C)              C in {0, 1}
  loss_removed       = 1 - strat_loss(1) / strat_loss(0)
  share_C01          = (RG_L(0.1) - RG_L(0)) / (RG_L(1) - RG_L(0))
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent
PREFIX = "Figure5_"
AVG_WINDOW = 30.0  # s
S_PER_DAY = 86400.0  # CSV rates are per second; Table 1 uses kg COD m^-3 d^-1
T_END = 600.0  # s

REACTORS = {"batch": "Batch", "cstr": "CSTR"}
CASES = {  # file suffix -> (initial condition, C_gt), in the row order of Table 1
    "layeredNoBubbles": ("Layered", 0.0),
    "layeredLessBubbles": ("Layered", 0.1),
    "layered": ("Layered", 1.0),
    "mixedNoBubbles": ("Mixed", 0.0),
    "mixed": ("Mixed", 1.0),
}
BASELINE = {"Layered": "layeredNoBubbles", "Mixed": "mixedNoBubbles"}
METRICS = {
    "strat_loss_C0": "Stratification loss, C_gt = 0 (%)",
    "strat_loss_C1": "Stratification loss, C_gt = 1.0 (%)",
    "loss_removed": "Stratification loss removed by bubbling (%)",
    "share_C01": "Gain at C_gt = 0.1 / gain at C_gt = 1.0 (%)",
}


def load(reactor: str, case: str) -> pd.DataFrame:
    path = DATA / f"{PREFIX}{reactor}_{case}.csv"
    if not path.is_file():
        raise SystemExit(f"Missing data file: {path}")
    return pd.read_csv(path, comment="#")


def end_values(reactor: str) -> pd.Series:
    """Window-averaged RG_ch4 [kg COD m^-3 d^-1] at the end of the run, indexed by case."""
    rg = {}
    for case in CASES:
        df = load(reactor, case)
        rg[case] = df.loc[df["Time"] >= T_END - AVG_WINDOW, "RGch4"].mean() * S_PER_DAY
    return pd.Series(rg)


def deltas(rg: pd.Series) -> pd.Series:
    """Relative change vs the non-bubbling case with the same initial condition [%]."""
    return pd.Series({c: (rg[c] / rg[BASELINE[ic]] - 1) * 100 for c, (ic, _) in CASES.items()})


def metrics(rg: pd.Series) -> pd.Series:
    L0, L01, L1 = rg["layeredNoBubbles"], rg["layeredLessBubbles"], rg["layered"]
    M0, M1 = rg["mixedNoBubbles"], rg["mixed"]
    loss0, loss1 = 1 - L0 / M0, 1 - L1 / M1
    return pd.Series({
        "strat_loss_C0": loss0 * 100,
        "strat_loss_C1": loss1 * 100,
        "loss_removed": (1 - loss1 / loss0) * 100,
        "share_C01": (L01 - L0) / (L1 - L0) * 100,
    })


def compute() -> dict:
    res = {}
    for r in REACTORS:
        rg = end_values(r)
        res[r] = {"rg": rg, "delta": deltas(rg), "m": metrics(rg)}
    return res


def print_table(res: dict) -> None:
    """Print the results in the layout of Table 1."""
    head = f"{'Initial condition':<18}{'C_gt':>5}"
    for name in REACTORS.values():
        head += f"{name + ' RG_ch4':>16}{'Delta (%)':>11}"
    rule = "-" * len(head)
    print(f"Table 1: RG_ch4 [kg COD m^-3 d^-1], mean over t = {T_END - AVG_WINDOW:g}-{T_END:g} s")
    print(rule, head, rule, sep="\n")
    previous_ic = None
    for case, (ic, c_gt) in CASES.items():
        line = f"{ic if ic != previous_ic else '':<18}{'0' if c_gt == 0 else f'{c_gt:.1f}':>5}"
        for r in REACTORS:
            d = res[r]["delta"][case]
            line += f"{res[r]['rg'][case]:>16.4f}{'--' if case in BASELINE.values() else f'{d:+.1f}':>11}"
        print(line)
        previous_ic = ic
    print(rule)
    for key, label in METRICS.items():
        decimals = 0 if key in ("loss_removed", "share_C01") else 1
        print(f"{label:<45}" + "".join(f"{res[r]['m'][key]:>13.{decimals}f}" for r in REACTORS))
    print(rule)


if __name__ == "__main__":
    print_table(compute())
