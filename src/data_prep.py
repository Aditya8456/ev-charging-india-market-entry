"""
data_prep.py
Cleans the two raw Vahan Dashboard exports into tidy CSVs used by the analysis notebook.

Inputs (in data/raw/):
- vahan_fuel_state_2026.xlsx           -> fuel-type x state registration counts, 2026 (year-to-date)
- vahan_ev_type_calendar_2020_2026.xlsx -> EV-type x calendar-year registration counts, 2020-2026

Outputs (in data/processed/):
- ev_national_trend.csv     -> yearly national EV registrations by EV type, 2020-2026
- ev_state_2026.csv         -> state-wise EV registrations + total vehicle registrations + EV penetration %, 2026 YTD
"""

import pandas as pd
from pathlib import Path

RAW_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
PROCESSED_DIR = Path(__file__).resolve().parents[1] / "data" / "processed"
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# EV-type row labels as they appear in both raw files
EV_TYPES = ["ELECTRIC(BOV)", "PLUG-IN HYBRID EV", "PURE EV", "STRONG HYBRID EV"]


def _to_numeric(series: pd.Series) -> pd.Series:
    """Vahan exports numbers as comma-formatted strings, e.g. '1,712,499'."""
    return pd.to_numeric(series.astype(str).str.replace(",", "", regex=False), errors="coerce")


def clean_national_trend() -> pd.DataFrame:
    """Yearly national EV registrations by EV type, 2020-2026 (2026 is year-to-date)."""
    df = pd.read_excel(RAW_DIR / "vahan_ev_type_calendar_2020_2026.xlsx", header=2)
    df = df[df["Fuel"] != "Total"].copy()
    year_cols = [c for c in df.columns if str(c).isdigit()]
    for c in year_cols:
        df[c] = _to_numeric(df[c])
    df = df.rename(columns={"Fuel": "ev_type"})
    tidy = df.melt(id_vars="ev_type", value_vars=year_cols, var_name="year", value_name="registrations")
    tidy["year"] = tidy["year"].astype(int)
    tidy.to_csv(PROCESSED_DIR / "ev_national_trend.csv", index=False)
    return tidy


def clean_state_2026() -> pd.DataFrame:
    """State-wise EV registrations, total registrations, and EV penetration %, 2026 YTD."""
    df = pd.read_excel(RAW_DIR / "vahan_fuel_state_2026.xlsx", header=2)
    state_cols = [c for c in df.columns if c not in ("Fuel", "Total")]
    for c in state_cols:
        df[c] = _to_numeric(df[c])

    total_row = df[df["Fuel"] == "Total"][state_cols].iloc[0]
    ev_rows = df[df["Fuel"].isin(EV_TYPES)][state_cols]
    ev_total_by_state = ev_rows.sum(axis=0)

    out = pd.DataFrame({
        "state": state_cols,
        "ev_registrations_2026_ytd": ev_total_by_state.values,
        "total_registrations_2026_ytd": total_row.values,
    })
    out["ev_penetration_pct"] = (out["ev_registrations_2026_ytd"] / out["total_registrations_2026_ytd"] * 100).round(2)
    out = out.sort_values("ev_registrations_2026_ytd", ascending=False).reset_index(drop=True)
    out.to_csv(PROCESSED_DIR / "ev_state_2026.csv", index=False)
    return out


if __name__ == "__main__":
    trend = clean_national_trend()
    state = clean_state_2026()
    print("National trend (head):")
    print(trend.head(10))
    print("\nState 2026 (top 10 by EV volume):")
    print(state.head(10))
