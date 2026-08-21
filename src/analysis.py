"""
analysis.py
Runs the full market-sizing analysis for the EV charging India market-entry case,
and saves every chart used in the deck to outputs/.

Run after src/data_prep.py has produced data/processed/*.csv

Usage:
    python src/analysis.py
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
PROCESSED_DIR = BASE_DIR / "data" / "processed"
OUTPUTS_DIR = BASE_DIR / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 150,
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

# ---------------------------------------------------------------------------
# 1. Load processed data
# ---------------------------------------------------------------------------
trend = pd.read_csv(PROCESSED_DIR / "ev_national_trend.csv")
state = pd.read_csv(PROCESSED_DIR / "ev_state_2026.csv")

trend_pivot = trend.pivot(index="year", columns="ev_type", values="registrations")
trend_pivot["Total"] = trend_pivot.sum(axis=1)

# NOTE (assumption/caveat): 2026 figures are YEAR-TO-DATE, not a full calendar year
# (data pulled mid-2026). Do not read the 2025 -> 2026 drop as a market slowdown.
LAST_FULL_YEAR = 2025

# ---------------------------------------------------------------------------
# 2. Chart 1 — National EV registration trend by type (2020-2026 YTD)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 5.5))
colors = {"ELECTRIC(BOV)": "#4C72B0", "PURE EV": "#55A868", "STRONG HYBRID EV": "#C44E52", "PLUG-IN HYBRID EV": "#8172B2"}
bottom = pd.Series(0, index=trend_pivot.index)
for ev_type in ["ELECTRIC(BOV)", "PURE EV", "STRONG HYBRID EV", "PLUG-IN HYBRID EV"]:
    ax.bar(trend_pivot.index.astype(str), trend_pivot[ev_type], bottom=bottom,
           label=ev_type, color=colors[ev_type])
    bottom += trend_pivot[ev_type]

ax.set_title("India EV Registrations by Type, 2020-2026", fontweight="bold")
ax.set_ylabel("Vehicles Registered")
ax.set_xlabel("Year (2026 = year-to-date)")
ax.legend(frameon=False, loc="upper left")
ax.axvline(x=6, color="grey", linestyle="--", linewidth=0.8)
ax.annotate("2026 is\nYTD, not\nfull year", xy=(6, trend_pivot["Total"].max() * 0.85),
            fontsize=8, color="grey", ha="left")
fig.tight_layout()
fig.savefig(OUTPUTS_DIR / "01_national_ev_trend.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# 3. Chart 2 — PURE EV (4-wheeler) growth specifically
#    Rationale: PURE EV (4-wheelers) is the segment most dependent on PUBLIC
#    charging infrastructure. ELECTRIC(BOV) is dominated by 2W/3W, which
#    overwhelmingly charge at home or at local shops, not at public DC stations.
# ---------------------------------------------------------------------------
pure_ev = trend_pivot["PURE EV"]
fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(pure_ev.index.astype(str), pure_ev.values, marker="o", linewidth=2.5, color="#55A868")
for x, y in zip(pure_ev.index.astype(str), pure_ev.values):
    ax.annotate(f"{y:,.0f}", (x, y), textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)
ax.set_title("PURE EV (4-Wheeler) Registrations — the Public-Charging-Dependent Segment",
             fontweight="bold", fontsize=11)
ax.set_ylabel("Vehicles Registered")
ax.set_xlabel("Year (2026 = year-to-date)")
fig.tight_layout()
fig.savefig(OUTPUTS_DIR / "02_pure_ev_trend.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# 4. Chart 3 — Top 15 states by EV volume (2026 YTD)
# ---------------------------------------------------------------------------
top15_volume = state.sort_values("ev_registrations_2026_ytd", ascending=False).head(15)
fig, ax = plt.subplots(figsize=(9, 6))
ax.barh(top15_volume["state"][::-1], top15_volume["ev_registrations_2026_ytd"][::-1], color="#4C72B0")
ax.set_title("Top 15 States by EV Registration Volume (2026 YTD)", fontweight="bold")
ax.set_xlabel("EV Registrations (2026 YTD)")
fig.tight_layout()
fig.savefig(OUTPUTS_DIR / "03_top_states_by_volume.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# 5. Chart 4 — Top 15 states by EV penetration % (EV share of all vehicle regs)
# ---------------------------------------------------------------------------
top15_pen = state[state["total_registrations_2026_ytd"] > 50000].sort_values(
    "ev_penetration_pct", ascending=False).head(15)  # filter out tiny UTs that distort %
fig, ax = plt.subplots(figsize=(9, 6))
ax.barh(top15_pen["state"][::-1], top15_pen["ev_penetration_pct"][::-1], color="#55A868")
ax.set_title("Top 15 States by EV Penetration Rate (2026 YTD)\n(states with >50k total registrations only)",
             fontweight="bold", fontsize=11)
ax.set_xlabel("EV Penetration (%)")
fig.tight_layout()
fig.savefig(OUTPUTS_DIR / "04_top_states_by_penetration.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# 6. Chart 5 — Volume vs. Penetration quadrant (pilot city/state selection)
# ---------------------------------------------------------------------------
plot_df = state[state["total_registrations_2026_ytd"] > 50000].copy()
med_vol = plot_df["ev_registrations_2026_ytd"].median()
med_pen = plot_df["ev_penetration_pct"].median()

fig, ax = plt.subplots(figsize=(10, 7))
ax.scatter(plot_df["ev_registrations_2026_ytd"], plot_df["ev_penetration_pct"],
           s=80, color="#4C72B0", alpha=0.8, edgecolor="white")
for _, row in plot_df.iterrows():
    if row["ev_registrations_2026_ytd"] > med_vol or row["ev_penetration_pct"] > med_pen:
        ax.annotate(row["state"], (row["ev_registrations_2026_ytd"], row["ev_penetration_pct"]),
                    fontsize=8, xytext=(5, 5), textcoords="offset points")
ax.axvline(med_vol, color="grey", linestyle="--", linewidth=0.8)
ax.axhline(med_pen, color="grey", linestyle="--", linewidth=0.8)
ax.set_title("Pilot Market Selection: EV Volume vs. Penetration Rate (2026 YTD)", fontweight="bold", fontsize=11)
ax.set_xlabel("EV Registration Volume (2026 YTD)")
ax.set_ylabel("EV Penetration (%)")
ax.text(ax.get_xlim()[1] * 0.98, ax.get_ylim()[1] * 0.98, "High volume\n+ High penetration\n(priority targets)",
        ha="right", va="top", fontsize=8, color="#333333", style="italic")
fig.tight_layout()
fig.savefig(OUTPUTS_DIR / "05_pilot_market_quadrant.png")
plt.close(fig)

# ---------------------------------------------------------------------------
# 7. Market sizing — TAM / SAM / SOM
#    All assumptions are labeled explicitly. These are NOT sourced figures —
#    they are stated modeling assumptions for a case-study exercise.
# ---------------------------------------------------------------------------

# --- Assumptions (edit these to test sensitivity) ---
ASSUMPTIONS = {
    "pure_ev_public_charging_share": 0.70,   # % of PURE EV owners who rely on public/away-from-home charging
    "bov_public_charging_share": 0.15,       # % of ELECTRIC(BOV) (mostly 2W/3W/e-rickshaw) using public charging (fleet/shared use)
    "sessions_per_ev_per_week": 1.5,         # avg public charging sessions per addressable EV per week
    "kwh_per_session": 25,                   # avg energy delivered per public charging session
    "sessions_per_charger_per_day": 6,       # utilization assumption per public charging point
    "sam_state_share_of_tam": None,          # computed below from top-10 states' share of national EV volume
    "som_year1_share_of_sam": 0.05,          # realistic capturable share for a new entrant, Year 1
    "som_year3_share_of_sam": 0.15,          # realistic capturable share for a new entrant, Year 3
}

latest = trend_pivot.loc[LAST_FULL_YEAR]  # use last FULL year (2025) as the base, not partial 2026
pure_ev_addressable = latest["PURE EV"] * ASSUMPTIONS["pure_ev_public_charging_share"]
bov_addressable = latest["ELECTRIC(BOV)"] * ASSUMPTIONS["bov_public_charging_share"]
addressable_ev_parc = pure_ev_addressable + bov_addressable

sessions_per_year = addressable_ev_parc * ASSUMPTIONS["sessions_per_ev_per_week"] * 52
kwh_per_year = sessions_per_year * ASSUMPTIONS["kwh_per_session"]
chargers_needed_tam = sessions_per_year / (ASSUMPTIONS["sessions_per_charger_per_day"] * 365)

# SAM: restrict to top-10 states by EV volume (where a new entrant would realistically focus first)
top10_states = state.sort_values("ev_registrations_2026_ytd", ascending=False).head(10)
sam_state_share = top10_states["ev_registrations_2026_ytd"].sum() / state["ev_registrations_2026_ytd"].sum()
ASSUMPTIONS["sam_state_share_of_tam"] = round(sam_state_share, 3)

sam_sessions_per_year = sessions_per_year * sam_state_share
sam_kwh_per_year = kwh_per_year * sam_state_share
sam_chargers_needed = chargers_needed_tam * sam_state_share

som_year1_chargers = sam_chargers_needed * ASSUMPTIONS["som_year1_share_of_sam"]
som_year3_chargers = sam_chargers_needed * ASSUMPTIONS["som_year3_share_of_sam"]

# --- YoY growth of PURE EV segment (2024 -> 2025) ---
# NOTE: PURE EV volume was near-zero through 2023 (pre-launch/negligible base), so a
# 2023-2025 CAGR is meaningless (denominator ~0 produces a distorted %). 2024 is the
# first year with a meaningful base, so we use 2024->2025 YoY growth instead.
pure_ev_2024 = trend_pivot.loc[2024, "PURE EV"]
pure_ev_2025 = trend_pivot.loc[2025, "PURE EV"]
pure_ev_yoy_growth = (pure_ev_2025 / pure_ev_2024) - 1 if pure_ev_2024 > 0 else None

summary_lines = [
    "EV CHARGING INDIA — MARKET SIZING SUMMARY",
    "=" * 50,
    "",
    f"Base year for sizing: {LAST_FULL_YEAR} (last full calendar year of data)",
    f"National PURE EV (4W) registrations, {LAST_FULL_YEAR}: {latest['PURE EV']:,.0f}",
    f"National ELECTRIC(BOV) (2W/3W) registrations, {LAST_FULL_YEAR}: {latest['ELECTRIC(BOV)']:,.0f}",
    f"PURE EV YoY growth (2024 -> 2025): {pure_ev_yoy_growth:.0%}" if pure_ev_yoy_growth else "",
    "",
    "--- Assumptions (sensitivity-testable) ---",
    *[f"  {k}: {v}" for k, v in ASSUMPTIONS.items()],
    "",
    "--- TAM (National) ---",
    f"  Addressable public-charging-dependent EV parc: {addressable_ev_parc:,.0f} vehicles",
    f"  Charging sessions / year: {sessions_per_year:,.0f}",
    f"  Energy demand / year: {kwh_per_year:,.0f} kWh",
    f"  Charging points needed (at {ASSUMPTIONS['sessions_per_charger_per_day']} sessions/day/charger): {chargers_needed_tam:,.0f}",
    "",
    f"--- SAM (Top 10 states, {sam_state_share:.0%} of national EV volume) ---",
    f"  Charging sessions / year: {sam_sessions_per_year:,.0f}",
    f"  Energy demand / year: {sam_kwh_per_year:,.0f} kWh",
    f"  Charging points needed: {sam_chargers_needed:,.0f}",
    "",
    "--- SOM (New entrant, realistic capturable share) ---",
    f"  Year 1 ({ASSUMPTIONS['som_year1_share_of_sam']:.0%} of SAM): {som_year1_chargers:,.0f} charging points",
    f"  Year 3 ({ASSUMPTIONS['som_year3_share_of_sam']:.0%} of SAM): {som_year3_chargers:,.0f} charging points",
    "",
    "--- Top 10 states by EV volume (2026 YTD) ---",
]
for _, row in top10_states.iterrows():
    summary_lines.append(
        f"  {row['state']}: {row['ev_registrations_2026_ytd']:,.0f} EVs "
        f"({row['ev_penetration_pct']:.1f}% penetration)"
    )

summary_text = "\n".join(summary_lines)
print(summary_text)

with open(OUTPUTS_DIR / "market_sizing_summary.txt", "w") as f:
    f.write(summary_text)
