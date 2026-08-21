# Should a Global EV Charging Network Enter the Indian Market?

*A market-entry case study — market sizing, competitive landscape, and pilot-market selection for EV charging infrastructure in India, built on real Vahan Dashboard registration data (2020-2026).*

## 1. Problem Statement

Should a global EV charging network enter India, and if so, what is the optimal entry strategy — market focus, entry mode, and business model — to capture early-mover advantage in a fragmented, policy-driven market?

## 2. Why This Matters

- India's EV market has shifted structurally since 2024: 4-wheeler EVs (`PURE EV`) have overtaken 2W/3W EVs (`ELECTRIC(BOV)`) as the largest registration segment — and 4-wheelers are the segment most dependent on *public* charging infrastructure (see Finding 1 below).
- Government policy tailwinds: FAME-II, PLI for advanced battery storage, and aggressive state-level EV policies (Delhi, Maharashtra, Karnataka).
- The charging-infrastructure market is still fragmented — no dominant player has established a clear moat yet, making this a live, high-stakes strategic decision.

## 3. Approach (Situation → Complication → Resolution)

**Situation**
- National EV registrations grew from ~126K (2020) to ~2.47M (2025) — a structural shift, not a niche trend.
- `PURE EV` (4-wheelers) grew from a negligible base in 2023 to 1.57M registrations in 2025 — a 217% YoY jump (2024→2025).

**Complication**
- 2W/3W EVs (`ELECTRIC(BOV)`) — still ~32% of 2025 volume — overwhelmingly charge at home or at local shops, not at public stations. A charging network's real addressable demand is narrower than "total EV registrations" suggests.
- EV adoption is geographically uneven: the top 10 states account for ~73% of national EV volume, but volume and penetration-rate leaders aren't the same states (see Finding 2).

**Resolution**
- Market sizing (TAM / SAM / SOM) — built bottom-up from registration data, isolating the public-charging-dependent segment
- Pilot-state selection — cross-referencing EV volume against EV penetration rate
- *(Entry mode recommendation, unit economics, and full competitive landscape are flagged as next steps — see Section 8; this phase focused on getting the market-sizing foundation right using real government data.)*

## 4. Data Sources

- **Vahan Dashboard** (Ministry of Road Transport & Highways, Govt. of India) — two exports used directly in this analysis:
  - `data/raw/vahan_ev_type_calendar_2020_2026.xlsx` — national EV registrations by EV type, 2020-2026
  - `data/raw/vahan_fuel_state_2026.xlsx` — all-fuel-type registrations by state, 2026 (year-to-date)
- Not yet incorporated (flagged for next phase): NITI Aayog / Ministry of Heavy Industries EV adoption targets, JMK Research / CEEW market reports, competitor funding data (Statiq, ChargeZone, Tata Power EZ Charge) — see `data/sources.md` for the tracking template.

**Important data caveat:** the 2026 figures in both files are **year-to-date**, not a full calendar year (data pulled mid-2026) — the analysis uses 2025 as the base year for all sizing calculations to avoid understating demand.

## 5. Key Findings

**Finding 1 — The addressable market for public charging is narrower than "total EVs."**
`PURE EV` (4-wheelers) overtook `ELECTRIC(BOV)` (2W/3W) as the largest EV segment starting 2024, and is the segment most reliant on public charging infrastructure (home charging is often unavailable for urban 4W owners; 2W/3W predominantly charge at home). PURE EV grew 217% YoY (2024→2025).

**Finding 2 — Karnataka is the standout pilot-state candidate.**
Cross-referencing EV registration volume against EV penetration rate (states with >50K total vehicle registrations, to exclude small UTs that distort percentages): Karnataka is the only state ranking in the top tier on *both* dimensions — #3 nationally by volume (~199K EVs) and 14.1% penetration. Kerala and Odisha lead penetration (~14.9%) but at roughly half Karnataka's volume; Uttar Pradesh and Maharashtra lead volume but sit mid-pack on penetration (~11%).

**Finding 3 — Market sizing (assumption-driven, see notebook for full detail):**

| Metric | TAM (National) | SAM (Top 10 states, 73% of EV volume) | SOM (New entrant) |
|---|---|---|---|
| Charging points needed | ~43,000 | ~31,000 | Yr 1: ~1,600 · Yr 3: ~4,700 |

*(Full assumptions — public-charging adoption share, sessions/week, kWh/session, charger utilization — are documented and editable in `src/analysis.py`; regenerate via `python src/analysis.py`.)*

## 6. Tools Used

- Python (pandas, matplotlib) for data cleaning, market sizing, and all charts
- Jupyter notebook (`notebooks/market-sizing.ipynb`) for the interactive walkthrough
- [Tableau / PowerPoint — pending] for the final deck

## 7. Deliverables

- 📓 Analysis notebook: `notebooks/market-sizing.ipynb`
- 🐍 Reusable scripts: `src/data_prep.py` (cleaning), `src/analysis.py` (market sizing + charts)
- 📊 Charts: `outputs/01_national_ev_trend.png` through `05_pilot_market_quadrant.png`
- 📄 Full numeric summary: `outputs/market_sizing_summary.txt`
- 📁 Raw + processed data: `data/raw/`, `data/processed/`
- 🎞️ Slide deck: `slides/ev-india-entry-case.pdf` *(not yet built — see Section 8)*

## 8. Limitations & What I'd Do With More Time

- **Session/kWh/utilization assumptions are placeholders**, not sourced figures — they need to be pressure-tested against real operator data (e.g. back-calculating utilization from Statiq/ChargeZone's disclosed station counts and funding rounds) before the TAM/SAM/SOM numbers should be treated as more than directional.
- **State-level data is a single-year (2026 YTD) snapshot**, not a time series — I can rank states by current volume/penetration, but can't yet show *growth trajectory* by state, which would strengthen pilot-city selection further.
- **Grid capacity and real estate cost data at the city level were not available** in this dataset — pilot-city (as opposed to pilot-state) selection would need this to be rigorous, and currently relies only on state-level EV signals.
- **Not yet built:** competitive landscape mapping, entry-mode recommendation (JV/acquisition/organic), and per-station unit economics/financial model. These are the natural next phase once the market-sizing foundation above is validated.

---

*This project was built as part of consulting case-interview preparation, applying a structured (SCR) framework to a live, real-world strategic question, grounded in real government registration data.*
