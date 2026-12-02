# reopt-pysam

full_name: TukuCorp/reopt-pysam
description: None
homepage: None
language: HTML  size_kb: 90245  branch: main
created: 2026-02-02T04:36:48Z  pushed: 2026-10-22T22:42:13Z  updated: 2026-10-22T22:42:17Z
stars: 0  forks: 0

## Languages
HTML: 2597823 bytes (49.46%)
Python: 2470113 bytes (47.03%)
Julia: 117533 bytes (2.24%)
PowerShell: 57147 bytes (1.09%)
JavaScript: 10090 bytes (0.19%)

## README
name: README.md  size: 13263
# REopt PySAM VN

Techno-economic optimization and finance modeling for solar, wind, storage, and corporate PPA workflows in Vietnam using [NREL REopt.jl](https://github.com/NREL/REopt.jl) plus PySAM.

## Analysis Modes — onsite & offsite/DPPA

The key function is analyzing future Vietnam projects in two modes from one descriptor (`DealConfig`), via the first-class `reopt_pysam_vn.analysis` package — see **[docs/onsite_vs_offsite.md](docs/onsite_vs_offsite.md)**.

| Mode | What | Entry point | CLI |
|---|---|---|---|
| **Onsite (BTM)** | REopt PV+BESS sizing/dispatch vs EVN TOU | `run_onsite(deal_config)` → `OnsiteResult` | `python -m reopt_pysam_vn.analysis onsite ...` |
| **Offsite / DPPA** | PySAM developer finance + CfD settlement + strike search | `run_offsite_dppa(deal_config)` → `OffsiteDppaResult` | `python -m reopt_pysam_vn.analysis offsite_dppa ...` |

```python
from reopt_pysam_vn.analysis import DealConfig, run_onsite, run_offsite_dppa
```

The bespoke per-deal modules under `integration/` (`dppa_case_1/2/3`, `dppa_samsung_ttc`, `ninhsim_solar_storage_60pct`) remain the orchestration engines behind a registry and are **deprecated as direct entry points** — new work should call `reopt_pysam_vn.analysis`. `run_offsite_dppa` serves two registered cases today — `DPPA_SAMSUNG_TTC` (derives generation internally from PySAM/PVWatts) and `DPPA_CASE_1_NINHSIM` (consumes a REopt `results` dict plus the `scenario` it was solved from) — and any **unregistered** `case` now routes to a **generic fallback orchestrator** that returns a `directional`-flagged result (`quality.orchestrator == "generic_vn_dppa"`), so the free-text **Case id** field is meaningful. A further bespoke deal is registered via `register_orchestrator(case, fn)` from `reopt_pysam_vn.analysis.offsite_dppa`; orchestrators that consume a REopt solve must accept `results=` and `scenario=` per the widened contract. Samsung-TTC has a bit-for-bit parity check (`tests/python/analysis/test_samsung_ttc_parity.py`); it is a **local-only diagnostic** — it is excluded from CI and currently `xfail`ed pending the divergence documented in `reports/2026-07-26-samsung-parity-diagnosis.md`.

An offsite run needs either an `extracted` payload (the `*_extracted_inputs.json` dict) **or** a `deal_config.load["loads_kw"]` 8760-hour series — when only the latter is supplied, `extracted` is derived via `analysis.extracted.build_extracted_inputs` (CLI: `offsite_dppa --derive-extracted`). There is also an internal, localhost-only web UI over this package — see [`src/python/reopt_pysam_vn/webapp/README.md`](src/python/reopt_pysam_vn/webapp/README.md).

## Tech Stack

- **NREL REopt web API** (`developer.nlr.gov`) is the primary solve path, driven by
  `reopt_pysam_vn.reopt.preprocess` (Vietnam-specific defaults) + `reopt_pysam_vn.webapp.service`.
- **PySAM 7.1.0** (`nrel-pysam`) for developer/Single-Owner finance modeling.
- **Python 3.10+** for REopt preprocessing, PySAM integration, analytics, and tests.
- **Julia 1.10** + REopt.jl v0.56.4, retained in `legacy/julia/` for offline
  local solves and the Decree 57/243 rooftop-solar export-cap JuMP
  constraint (no Python equivalent exists). Not on the primary path and not
  run in CI — see `legacy/julia/README.md`.
- **Pipeline (both engines):** `Scenario(dict)` → `REoptInputs(s)` → `run_reopt(m, inputs)` → results dict

## Project Structure

```
data/
  vietnam/                 Versioned Vietnam-specific policy data
  raw/saigon18/            Source workbook for the Saigon18 case study
  interim/saigon18/        Extracted and transformed Saigon18 inputs
src/
  python/
    reopt_pysam_vn/
      analysis/            Public API: DealConfig, run_onsite, run_offsite_dppa, CLI
      common/              Shared helpers, incl. the canonical assumptions resolver
      reopt/               REopt-specific Python package code
      pysam/               PySAM package scaffolding and finance modules
      integration/         Cross-engine bridge code
      webapp/              FastAPI localhost UI over analysis/
scripts/
  python/
    reopt/                 REopt-oriented Python workflows
    pysam/                 PySAM-oriented Python workflows
    integration/           Combined case-study and reporting workflows
legacy/
  julia/                   Archived Julia preprocessing/solve layer — see legacy/julia/README.md
plans/
  active/                  Current planning docs
  archive/                 Historical planning docs
tests/
  python/
    reopt/                 Python REopt tests
    pysam/                 Python PySAM tests
    integration/           Python integration and case-study tests
  cross_language/          Julia/Python cross-validation tests (not CI-collected)
  baselines/               Regression baselines
```

## Quick Start

```powershell
# 1. Set API keys (or put them in NREL_API.env — see NREL_API.env.example)
$env:NREL_DEVELOPER_API_KEY = "your-key"
$env:NREL_DEVELOPER_EMAIL   = "your-email"

# 2. Validate inputs (no solver — fast). Local Julia solve path (legacy/julia/):
$env:JULIA_PKG_PRECOMPILE_AUTO = "0"
julia --project=legacy/julia --compile=min legacy/julia/scripts/run_vietnam_scenario.jl --no-solve

# 3. Run full optimization (HiGHS solver, ~60s first run)
julia --project=legacy/julia --compile=min legacy/julia/scripts/run_vietnam_scenario.jl

# Output lands in artifacts/results/examples/commercial-rooftop_reopt-results.json
```

## Saigon18 Workflow

```powershell
# 1. Extract the case-study workbook into canonical interim JSON
python scripts/python/reopt/extract_excel_inputs.py `
  --excel data/raw/saigon18/2026-01-29_saigon18_excel_model_v2.xlsm

# 2. Build canonical Saigon18 scenarios
python scripts/python/reopt/build_saigon18_reopt_input.py

# 3. Validate a canonical scenario without solving
$env:JULIA_PKG_PRECOMPILE_AUTO = "0"
julia --project=legacy/julia --compile=min legacy/julia/scripts/run_vietnam_scenario.jl `
  --scenario scenarios/case_studies/saigon18/2026-03-20_scenario-a_fixed-sizing_evntou.json `
  --no-solve

# 4. Solve a canonical scenario
julia --project=legacy/julia --compile=min legacy/julia/scripts/run_vietnam_scenario.jl `
  --scenario scenarios/case_studies/saigon18/2026-03-20_scenario-a_fixed-sizing_evntou.json

# Result lands in artifacts/results/saigon18/2026-03-20_scenario-a_fixed-sizing_evntou_reopt-results.json
```

## Vietnam Preprocessing Tool

The preprocessing tool applies Vietnam-specific defaults to any REopt input dict **before** `Scenario()` construction. Available in both Julia and Python with identical output.

### Usage (Julia)

```julia
include("legacy/julia/src/REoptVietnam.jl")
using .REoptVietnam

vn = load_vietnam_data()
d = JSON.parsefile("scenarios/templates/vn_commercial_rooftop_pv.json")
delete!(d, "_template")
apply_vietnam_defaults!(d, vn; customer_type="commercial", region="south")
s = Scenario(d)
```

### Usage (Python)

```python
from reopt_pysam_vn.reopt.preprocess import load_vietnam_data, apply_vietnam_defaults

vn = load_vietnam_data()
d = json.load(open("scenarios/templates/vn_commercial_rooftop_pv.json"))
d.pop("_template", None)
apply_vietnam_defaults(d, vn, customer_type="commercial", region="south")
```

### What it does

- Builds 8760 TOU energy rate series from EVN tariff data
- Zeros all US-specific incentives (ITC, MACRS, rebates)
- Sets Vietnam financial defaults (CIT 20%, discount rates, 25-year analysis)
- Sets grid emissions factor (0.681 tCO2e/MWh constant series)
- Applies PV/Wind/Battery/Generator costs by region (north/central/south)
- Configures Decree 57 export rules (20% cap, surplus purchase rate)
- **Non-destructive:** user values already in the dict are never overwritten

### Vietnam Data Files (`data/vietnam/`)

| File | Contents | Update Trigger |
|---|---|---|
| `vn_tariff_2025.json` | EVN TOU tariff by customer type & voltage | New EVN pricing decision |
| `vn_tech_costs_2025.json` | PV/Wind/Battery/Generator costs by region | Market price surveys |
| `vn_financial_defaults_2025.json` | CIT rates, discount rates, tax holidays | New CIT law or decree |
| `vn_emissions_2024.json` | Grid emission factor (HUST/MONRE study) | Annual MONRE study |
| `vn_export_rules_decree57.json` | Rooftop export cap, surplus rate, DPPA | New decree |

Update policy data by creating a new versioned file and changing one line in `manifest.json`.

## Scenario Templates

Pre-filled Vietnam templates in `scenarios/templates/` — override only Site/Load/sizing:

| Template | Use Case | Technologies |
|---|---|---|
| `vn_commercial_rooftop_pv.json` | Commercial building, HCMC | PV + Storage |
| `vn_industrial_pv_storage.json` | Industrial facility, south | PV + Storage |
| `vn_offgrid_microgrid.json` | Remote site, central | PV + Wind + Generator + Storage |
| `vn_hospital_resilience.json` | Hospital, HCMC (4h outage) | PV + Storage |

## Testing

4-layer test suite with a PowerShell test runner:

```powershell
.\tests\run_all_tests.ps1              # All layers (~15s for L1-3, ~60s+ for L4)
.\tests\run_all_tests.ps1 -SkipLayer4  # Fast: Layers 1-3 only
.\tests\run_all_tests.ps1 -SmokeOnly   # Layer 4 smoke tests (no solver)
.\tests\run_all_tests.ps1 -Layer 2     # Single layer only
```

| Layer | What | Speed |
|---|---|---|
| **1: Data Validation** | Schema compliance, value bounds | <2s |
| **2: Unit Tests** | All exported functions, edge cases | <3s |
| **3: Cross-Validation** | Julia vs Python identical output | <5s |
| **4: Integration** | Scenario construction, solver runs, regression baselines | ~30-60s/scenario |

## Python Setup

```powershell
python -m pip install -e ".[webapp]"
```

- PySAM support is now scaffolded through the `nrel-pysam` dependency.
- PySAM-specific tests are skipped automatically when the package is unavailable.

### Security note — API key rotation required

An NREL Developer API key was committed historically to this repository
(commits `3911032` and `b14bc0b`) and remains recoverable from git history
even though `NREL_API.env` itself is no longer tracked. The account owner
must rotate the key at the NREL Developer Network account page and update
the local, git-ignored `NREL_API.env` with the new value. No git history
rewrite is planned — rotation is the remediation.

## Generated Outputs

- Solve outputs live under `artifacts/results/` and comparison/summary reports under `artifacts/reports/` — these are **local-only and git-ignored** (regenerable from tracked source + `data/` + `scenarios/`). Scripts still write here; git does not track them.
- Generated HTML reports (`reports/*.html`) and decks (`present/`, `reports/decks/`) are likewise local-only. Markdown deliverables (`reports/*.md`) stay tracked.
- A small set of frozen **golden reference runs** is tracked under `examples/` so a fresh clone keeps representative results (see `examples/README.md`).
- Historical path changes are documented in `docs/legacy-path-map.md`.

## Script Paths (canonical)

The top-level `scripts/python/*.py` shim layer was removed (2026-06-12). Call scripts at their canonical subdir path instead — `scripts/python/{reopt,pysam,integration}/<name>.py`.

**Redirect rule for removed shims:** a former `scripts/python/<name>.py` now lives at `scripts/python/integration/<name>.py`, **except**:

| Former flat path | Canonical path |
|---|---|
| `scripts/python/extract_excel_inputs.py` | `scripts/python/reopt/extract_excel_inputs.py` |
| `scripts/python/build_saigon18_reopt_input.py` | `scripts/python/reopt/build_saigon18_reopt_input.py` |
| `scripts/python/dppa_settlement.py` | `scripts/python/reopt/dppa_settlement.py` |
| `scripts/python/equity_irr.py` | `scripts/python/reopt/equity_irr.py` |
| `scripts/python/compare_regimes.py` | `scripts/python/reopt/compare_regimes.py` |
| `scripts/python/compare_reopt_vs_excel.py` | `scripts/python/reopt/compare_reopt_vs_excel.py` |
| `scripts/python/bess_dispatch_analysis.py` | `scripts/python/reopt/bess_dispatch_analysis.py` |
| `scripts/python/two_part_tariff_sensitivity.py` | `scripts/python/reopt/two_part_tariff_sensitivity.py` |
| `scripts/python/strike_price_discovery.py` | `scripts/python/pysam/strike_price_discovery.py` |

**Relocated real scripts** (these were not shims — full implementations moved from the flat level into `integration/`): `generate_deck_2.py`, `generate_deck_3.py`, `generate_final_report.py`, `generate_phase3_report.py`, `generate_phase4_report.py`, `generate_phase5_report.py`, `generate_tou_migration_final_report.py` → all now under `scripts/python/integration/`. They write to cwd-relative paths, so run them from the repo root as before.

## Vietnam-Specific Notes

- The preprocessing tool automatically handles all Vietnam overrides: US incentive zeroing, grid emissions, EVN tariff, tech costs, and Decree 57 export rules.
- When using `loads_kw`, the `ElectricLoad.year` field is **required**.
- Outage modeling is a soft constraint by default — add `Site.min_resil_time_steps` for hard constraint.

## References

- [REopt.jl GitHub](https://github.com/NREL/REopt.jl)
- [REopt API Docs](https://developer.nlr.gov/docs/energy-optimization/reopt/v2/)
- [DeepWiki - REopt.jl Internals](https://deepwiki.com/NatLabRockies/REopt.jl)


## Tree summary
entries: 741
top reports: 148
top scripts: 133
top tests: 110
top src: 86
top research: 59
top scenarios: 52
top data: 43
top plans: 43
top (root file): 22
top docs: 17
top legacy: 17
top examples: 4
top ceba-review: 3
top .github: 2
top assets: 2
ext .py: 290
ext .md: 122
ext .html: 112
ext .json: 76
ext .jl: 9
ext .jsonl: 8
ext .ps1: 7
ext .txt: 6
ext .csv: 6
ext .toml: 3
ext .js: 2
ext .gz: 2
ext .yml: 1
ext .gitignore: 1
ext .example: 1
ext .gitkeep: 1
ext .xlsx: 1
ext .typed: 1

## Root files
.gitignore  (1825 bytes)
AGENTS.md  (8381 bytes)
NREL_API.env.example  (138 bytes)
README.md  (13263 bytes)
activeContext.md  (13755 bytes)
constraints-ci.txt  (5023 bytes)
lessons.md  (8018 bytes)
pyproject.toml  (2350 bytes)

## Images / previews (png jpg jpeg gif svg webp mp4 pdf)
count: 0

## HTML files
count: 112
assets/final-report-template.html  (17276 bytes)
assets/report-template.html  (17769 bytes)
examples/samsung-ttc_final-report.example.html  (18873 bytes)
reports/2026-08-07-final-ci-gate-integrity-and-second-orchestrator.html  (32182 bytes)
reports/2026-08-13-final-generic-deal-path-and-ci-integrity.html  (34692 bytes)
reports/archive/2026-03/2026-03-31-north-thuan-phase-1-environment-and-data-preparation.html  (17162 bytes)
reports/archive/2026-03/2026-03-31-north-thuan-phase-2-reopt-scenario-construction.html  (17142 bytes)
reports/archive/2026-03/2026-03-31-north-thuan-phase-3-local-julia-runner-and-solve-path.html  (17148 bytes)
reports/archive/2026-03/2026-03-31-north-thuan-phase-4-energy-comparison-extraction.html  (17828 bytes)
reports/archive/2026-03/2026-03-31-north-thuan-phase-5-dppa-settlement-post-processing.html  (17780 bytes)
reports/archive/2026-03/2026-03-31-north-thuan-phase-6-html-report-synthesis.html  (17493 bytes)
reports/archive/2026-04/2026-04-01-case-study-offtaker-physical-match-ranking.html  (19918 bytes)
reports/archive/2026-04/2026-04-01-ninhsim-phase-1-data-and-scenario-preparation.html  (11565 bytes)
reports/archive/2026-04/2026-04-02-ninhsim-commercial-candidate-memo.html  (22354 bytes)
reports/archive/2026-04/2026-04-02-ninhsim-customer-first-annual-path.html  (23610 bytes)
reports/archive/2026-04/2026-04-02-ninhsim-developer-revenue-and-offtaker-cost-path.html  (17426 bytes)
reports/archive/2026-04/2026-04-02-ninhsim-escalated-cppa-strike-path.html  (23543 bytes)
reports/archive/2026-04/2026-04-02-ninhsim-strike-sensitivity-bands.html  (22970 bytes)
reports/archive/2026-04/2026-04-04-ninhsim-pysam-phase-4-mvp.html  (21832 bytes)
reports/archive/2026-04/2026-04-04-ninhsim-pysam-phase-5-strike-price.html  (22931 bytes)
reports/archive/2026-04/2026-04-05-project-status-and-first-analysis-handoff.html  (21698 bytes)
reports/archive/2026-04/2026-04-08-ninhsim-solar-storage-60pct-dppa.html  (23203 bytes)
reports/archive/2026-04/2026-04-09-dppa-case-1-final.html  (22708 bytes)
reports/archive/2026-04/2026-04-09-dppa-case-1-phase-a.html  (19546 bytes)
reports/archive/2026-04/2026-04-09-dppa-case-1-phase-b.html  (19992 bytes)
reports/archive/2026-04/2026-04-09-dppa-case-1-phase-c.html  (20466 bytes)
reports/archive/2026-04/2026-04-14-dppa-case-2-phase-a.html  (25503 bytes)
reports/archive/2026-04/2026-04-14-dppa-case-2-phase-b.html  (26355 bytes)
reports/archive/2026-04/2026-04-14-dppa-case-2-phase-c.html  (25324 bytes)
reports/archive/2026-04/2026-04-14-dppa-case-2-phase-d.html  (25770 bytes)
reports/archive/2026-04/2026-04-15-dppa-case-2-final.html  (24611 bytes)
reports/archive/2026-04/2026-04-15-dppa-case-2-phase-e.html  (26383 bytes)
reports/archive/2026-04/2026-04-15-dppa-case-2-phase-f-fmp-overlay.html  (26474 bytes)
reports/archive/2026-04/2026-04-15-dppa-case-2-phase-g.html  (25776 bytes)
reports/archive/2026-04/2026-04-16-dppa-case-2-final.html  (25835 bytes)
reports/archive/2026-04/2026-04-20-dppa-case-3-phase-a.html  (22098 bytes)
reports/archive/2026-04/2026-04-20-dppa-case-3-phase-b.html  (28178 bytes)
reports/archive/2026-04/2026-04-21-dppa-case-3-final.html  (33811 bytes)
reports/archive/2026-04/2026-04-21-dppa-case-3-phase-cde.html  (13541 bytes)
reports/archive/2026-04/2026-04-21-dppa-case-3-phase-f.html  (29708 bytes)
reports/archive/2026-04/2026-04-29-vietnam-regime-registry-phase-1.html  (14933 bytes)
reports/archive/2026-04/2026-04-29-vietnam-regime-resolution-phase-2.html  (14030 bytes)
reports/archive/2026-04/2026-04-30-vietnam-regime-engine-phase-3.html  (31784 bytes)
reports/archive/2026-05/2026-05-04-allotrope-template-phase-1.html  (25346 bytes)
reports/archive/2026-05/2026-05-04-allotrope-template-phase-2.html  (31956 bytes)
reports/archive/2026-05/2026-05-06-allotrope-template-phase-3.html  (21855 bytes)
reports/archive/2026-05/2026-05-06-allotrope-template-phase-4.html  (22531 bytes)
reports/archive/2026-05/2026-05-06-allotrope-template-phase-5.html  (21688 bytes)
reports/archive/2026-05/2026-05-06-final-allotrope-template.html  (28321 bytes)
reports/archive/2026-05/2026-05-07-decision-963-tou-migration-final.html  (30804 bytes)
reports/archive/2026-05/2026-05-07-phase-01-decision-963-promotion.html  (8588 bytes)
reports/archive/2026-05/2026-05-19-operational-decision-engine.html  (22961 bytes)
reports/archive/2026-05/2026-05-19-validation-sprint-phase-01.html  (21979 bytes)
reports/archive/2026-05/2026-05-19-validation-sprint-phase-02.html  (23676 bytes)
reports/archive/2026-05/2026-05-19-validation-sprint-phase-03.html  (22895 bytes)
reports/archive/2026-05/2026-05-19-validation-sprint-phase-04.html  (24012 bytes)
reports/archive/2026-05/2026-05-23-gap01-phase-01.html  (26863 bytes)
reports/archive/2026-05/2026-05-23-gap01-phase-02.html  (22399 bytes)
reports/archive/2026-05/2026-05-23-gap01-phase-03.html  (19629 bytes)
reports/archive/2026-05/2026-05-23-gap01-phase-04.html  (20560 bytes)
reports/archive/2026-05/2026-05-23-gap04-phase-01.html  (26289 bytes)
reports/archive/2026-05/2026-05-23-gap04-phase-02.html  (22396 bytes)
reports/archive/2026-05/2026-05-25-gap02-phase-04.html  (22124 bytes)
reports/archive/2026-05/2026-05-25-gap04-phase-03.html  (26558 bytes)
reports/archive/2026-05/2026-05-29-gap03-phase-01.html  (23027 bytes)
reports/archive/2026-05/2026-05-29-gap03-phase-02.html  (23523 bytes)
reports/archive/2026-05/2026-05-29-gap03-phase-03.html  (22975 bytes)
reports/archive/2026-05/2026-05-30-final-gap05-regime-toggle.html  (28853 bytes)
reports/archive/2026-05/2026-05-30-gap05-phase-01.html  (29372 bytes)
reports/archive/2026-05/2026-05-30-gap05-phase-02.html  (22542 bytes)
reports/archive/2026-05/2026-05-30-gap05-phase-03.html  (20034 bytes)
reports/archive/2026-05/2026-05-30-saigon18-regime-comparison.html  (10793 bytes)
reports/archive/2026-06/2026-06-04-final-samsung-ttc-dppa.html  (18873 bytes)
reports/archive/2026-06/2026-06-04-samsung-ttc-phase-01.html  (29017 bytes)
reports/archive/2026-06/2026-06-04-samsung-ttc-phase-02.html  (24535 bytes)
reports/archive/2026-06/2026-06-04-samsung-ttc-phase-03.html  (24826 bytes)
reports/archive/2026-06/2026-06-12-final-sprint-1-repo-trim.html  (27918 bytes)
reports/archive/2026-06/2026-06-12-final-sprint-2-repo-trim.html  (26734 bytes)
reports/archive/2026-06/2026-06-12-sprint-1-phase-01-golden-examples.html  (22613 bytes)
reports/archive/2026-06/2026-06-12-sprint-1-phase-02-untrack-artifacts.html  (20796 bytes)

## Commits (first page)
2026-10-22T22:42:10Z  Untrack local Claude settings and log files
2026-10-07T22:05:40Z  auto backup 2026-10-08_05:05
2026-10-03T04:31:54Z  Add PPA platform fee evidence brief v3
2026-09-06T08:29:07Z  refactor(settlement): delete dead case-2 strike duplicate (step 7)
2026-09-06T08:15:59Z  refactor(settlement): samsung onto the typed seam via shared translators (step 6)
2026-09-06T08:01:53Z  refactor(settlement): case-2 buyer settlement over the typed core (step 5)
2026-09-06T07:42:38Z  refactor(settlement): green-path callers onto the typed seam (step 4)
2026-09-06T07:22:49Z  feat(settlement): typed engine variants over the list-level workhorse (step 3)
2026-09-06T07:10:12Z  feat(settlement): strike resolvers and typed SettlementInputs builder (step 2)
2026-09-06T06:58:19Z  feat(settlement): typed HourlySeries, MarketReference, resolve_market_reference (step 1)