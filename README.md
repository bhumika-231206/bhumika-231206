<div align="center">

![Bhumika Gupta — Applied Machine Learning and Data Science](docs/assets/banner.svg)

# Hi, I'm Bhumika Gupta 👋

**Applied Machine Learning · Data Science · Python Engineering**

Second-year B.Tech CSE student at IIIT Vadodara – International Campus Diu

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Bhumika_Gupta-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/bhumika-gupta-6668a4380/)
[![Email](https://img.shields.io/badge/Email-Contact_me-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:bgupta122306@gmail.com)
[![LeetCode](https://img.shields.io/badge/LeetCode-DebugDiva07-FFA116?style=flat-square&logo=leetcode&logoColor=black)](https://leetcode.com/u/DebugDiva07/)
[![CodeChef](https://img.shields.io/badge/CodeChef-gold__sheep__63-5B4638?style=flat-square&logo=codechef&logoColor=white)](https://www.codechef.com/users/gold_sheep_63)

</div>

I build research-driven software that connects machine learning, statistical evaluation, and practical applications. I'm particularly interested in reproducible ML experiments, reliable data pipelines, and open-source engineering.

<!-- PR-SUMMARY:START -->
As of 2026-12-27, GitHub lists **38 merged public external PRs across 35 upstream repositories**, **20 open non-draft PRs**, **6 drafts**, and **5 closed without merge**.
<!-- PR-SUMMARY:END -->

**[Projects & evidence](PROJECTS.md) · [Open-source case studies](CONTRIBUTIONS.md) · [Contribution tracker](OPEN_SOURCE_TRACKER.md) · [Monthly reports](MONTHLY_REPORTS.md) · [Research notes](research/README.md) · [Repository quality audit](QUALITY_AUDIT.md)**

## Featured projects

### [QueueLess](https://github.com/bhumika-231206/QueueLess) — Applied ML research & queue intelligence

A research prototype investigating whether queueing models and machine learning can estimate customer waiting times.

- Generated **97,238 synthetic observations** from **700 independent simulation runs** across 35 configurations.
- Compared statistical baselines, XGBoost, random forest, and hybrid approaches with protected in-distribution and out-of-distribution evaluation.
- On scoreable held-configuration synthetic test arrivals, XGBoost achieved **0.5605 min MAE** versus **1.0457 min** for the historical queue-state baseline on the 15-minute restricted waiting-time target.
- Integrated uncertainty-aware inference with FastAPI, React, SQLite, and Docker. The project documents failed approaches, model limitations, and 373 backend tests passed in the local release candidate. The reviewed project showcase has been published as v1.0.0.

**Research scope:** all predictive results are simulation-only; real-world predictive accuracy has not been demonstrated.

[![QueueLess CI](https://github.com/bhumika-231206/QueueLess/actions/workflows/ci.yml/badge.svg)](https://github.com/bhumika-231206/QueueLess/actions/workflows/ci.yml)

[Live interactive showcase](https://bhumika-231206.github.io/QueueLess/) · [v1.0.0 release](https://github.com/bhumika-231206/QueueLess/releases/tag/v1.0.0) · [Source & screenshots](https://github.com/bhumika-231206/QueueLess) · [Research report](https://github.com/bhumika-231206/QueueLess/blob/main/docs/PHASE3D_REPORT.md) · [Model card](https://github.com/bhumika-231206/QueueLess/blob/main/docs/MODEL_CARD.md) · [Architecture](https://github.com/bhumika-231206/QueueLess/blob/main/docs/ARCHITECTURE.md)

### PhishGuard — Experimental phishing analysis toolkit

A privacy-conscious research prototype exploring analysis of URLs, email text, and QR codes without visiting submitted destinations.

- Combines lexical URL features, machine learning, and explainable heuristic warnings; includes a local FastAPI dashboard and an on-demand browser extension.
- Examines model limitations and generalization across datasets. Scores are not calibrated probabilities, and a low score does not guarantee a link is safe.
- **Stack:** Python · FastAPI · scikit-learn · SQLite · browser extension.

[Explore the public demo](https://phishguard-bhumika-demo.expertcanal16.chatgpt.site) — a replay of fixed examples; no live scanning or private inputs.

### [OpenSource Compass](https://github.com/bhumika-231206/opensource-compass-v2) — Developer productivity platform

A full-stack product that helps developers discover GitHub issues, understand explainable opportunity rankings, and organize their contribution workflow.

- Metadata-based issue ranking, personalized recommendations, and deterministic contribution guidance.
- GitHub OAuth with PKCE, private workspaces, bookmarks, notes, and contribution tracking.
- FastAPI, React, PostgreSQL, SQLAlchemy, Alembic, and Docker-based hosting.

[![Compass CI](https://github.com/bhumika-231206/opensource-compass-v2/actions/workflows/ci.yml/badge.svg)](https://github.com/bhumika-231206/opensource-compass-v2/actions/workflows/ci.yml)

[Source & product gallery](https://github.com/bhumika-231206/opensource-compass-v2) · [Hosted app](https://opensource-compass-v2.onrender.com/) · [Ranking design](https://github.com/bhumika-231206/opensource-compass-v2/blob/main/docs/discovery-api.md)

### [DriftGuard](https://github.com/bhumika-231206/DriftGuard) — ML model monitoring & incident diagnostics

A local-first monitoring prototype separating feature and prediction drift, missing telemetry, and delayed-label model performance. Uses KS tests with Benjamini–Hochberg correction, PSI, coverage-aware binary classification metrics, SQLite evidence history, and an offline interactive dashboard.

Across **50 controlled synthetic batch evaluations**, the nuisance shift was detected in 10/10 trials without performance alerts, and the label-generating concept shift caused performance alerts in 10/10 trials without distribution alerts. These are synthetic demonstrations, not production guarantees.

v0.2 extends this with eight controlled evaluations on two bundled real datasets (Wisconsin Diagnostic Breast Cancer and Digits), bootstrap confidence intervals, descriptive subgroup audits, shared-cohort model comparison, incident triage, a local FastAPI API, and non-root Docker deployment. **32 tests pass**, with reproducible benchmarks and browser/container checks in CI. The dataset perturbations are artificial, not production incidents.

[Source & setup](https://github.com/bhumika-231206/DriftGuard) · [Benchmark](https://github.com/bhumika-231206/DriftGuard/blob/main/examples/benchmark.json) · [Methodology](https://github.com/bhumika-231206/DriftGuard/blob/main/docs/METHODOLOGY.md) · [Advanced evidence](https://github.com/bhumika-231206/DriftGuard/blob/main/examples/advanced/realdata.json) · [Advanced protocol](https://github.com/bhumika-231206/DriftGuard/blob/main/docs/ADVANCED.md)

## Research highlights

### [ML Research Lab](https://github.com/bhumika-231206/ml-research-lab)

Eleven controlled ML evaluation studies and two real-data validation benchmarks (Wine and Iris), totaling 130 seeded trials. The lab includes leakage, calibration, drift, imbalance, forecasting, tuning, fairness, permutation importance, conformal uncertainty, CPU inference, and feature selection; a local SQLite experiment registry, offline research dashboard, raw JSON/CSV evidence, and weekly numerical reproduction checks. These are reproducible educational experiments, not published research.

[Results](https://github.com/bhumika-231206/ml-research-lab/tree/main/results) · [Protocol](https://github.com/bhumika-231206/ml-research-lab/blob/main/docs/PROTOCOL.md)


![QueueLess synthetic evaluation comparison](docs/assets/research-mae.svg)

[Full evaluation report](https://github.com/bhumika-231206/QueueLess/blob/main/docs/PHASE3D_REPORT.md) · [Dataset card](https://github.com/bhumika-231206/QueueLess/blob/main/docs/DATASET_CARD.md) · [Model card](https://github.com/bhumika-231206/QueueLess/blob/main/docs/MODEL_CARD.md) · [System and experiment diagrams](https://github.com/bhumika-231206/QueueLess/blob/main/docs/ARCHITECTURE_DIAGRAMS.md)

## Open-source engineering

![Open-source impact including resolved PR merge rate](docs/assets/impact.svg)

![Merged contributions by technical domain](docs/assets/domains.svg)

[Monthly merge history and technical timeline](MONTHLY_REPORTS.md) (automatically regenerated).

I contribute fixes, regression tests, and analytical tooling to upstream projects.

| Selected merged PR | Contribution |
| --- | --- |
| [OpenUHI #112](https://github.com/Joaquincuevas/openuhi/pull/112) | Offline comparative urban heat data analysis notebook |
| [Macro Brief Agent #5](https://github.com/waaaaaaaowww/macro-brief-agent/pull/5) | Forecast scoring with Brier scores, calibration bins and DuckDB |
| [ML Failure Lab #152](https://github.com/sricharanreddycheruku/ml-failure-lab/pull/152) | Privacy-conscious split-overlap reporting and leakage diagnostics |
| [Overfit Audit #156](https://github.com/javadzareei/overfit-audit/pull/156) | Statistical CLI data validation and regression testing |
| [RASPA Skill #13](https://github.com/yimi528/RASPA-Skill/pull/13) | Validated scientific mixture-selectivity calculation |
| [PulseGrid #5](https://github.com/sultanofficial717/pulsegrid-data-fabric-v2/pull/5) | Data-quality reporting CLI with consistent SQLite snapshots and CDC quarantine counters |
| [LibreEvolve #842](https://github.com/LibreEvolve/libreevolve/pull/842) | Graph-labeling benchmark, exact verifier, and separate held-out evaluator |
| [DBLP Explorer #7](https://github.com/aliomar139/dblp-explorer/pull/7) | Unicode-aware research-topic matching and regression coverage |
| [OpenUHI #113](https://github.com/Joaquincuevas/openuhi/pull/113) | Offline city information CLI |
| [agentest #1108](https://github.com/srpadmanabhuni/agentest/pull/1108) | Deterministic AI agent evaluation traces |
| [jev-resilience #43](https://github.com/Vicente-MD/jev-resilience/pull/43) | Spring regression testing for payment data projection |
| [Variant A/B Testing #37](https://github.com/Arghyadevs/Variant-AB-Testing/pull/37) | Accessible experiment registry result count |

**[Explore my verified contribution case studies →](CONTRIBUTIONS.md)** · [Automated PR tracker](OPEN_SOURCE_TRACKER.md) · [All authored PRs](https://github.com/search?q=author%3Abhumika-231206+is%3Apr&type=pullrequests)

## Technical toolkit

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white) ![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) ![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![React](https://img.shields.io/badge/React-087EA4?style=flat-square&logo=react&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)


| Area | Technologies & methods |
| --- | --- |
| Languages | Python · C++ · Java · SQL |
| Applied ML | scikit-learn · XGBoost · SimPy · model evaluation · uncertainty estimation |
| Data science | pandas · NumPy · SciPy · Matplotlib · Jupyter · statistical analysis |
| Application development | FastAPI · React · TypeScript · PostgreSQL · SQLite · SQLAlchemy |
| Engineering | Git · Docker · GitHub Actions · pytest · Ruff · Playwright · Postman |

![Source-file breakdown in selected public application directories](docs/assets/technologies.svg)

File counts are computed from selected public project source directories; they do not measure individual proficiency.

## GitHub activity

[![Profile data refresh](https://github.com/bhumika-231206/bhumika-231206/actions/workflows/refresh-profile.yml/badge.svg)](https://github.com/bhumika-231206/bhumika-231206/actions/workflows/refresh-profile.yml)

![GitHub statistics](docs/assets/stats.svg)

![Contribution streak](docs/assets/streak.svg)

![Daily activity graph](docs/assets/activity.svg)

![Animated contribution snake](docs/assets/snake.svg)

These cards use GitHub contribution data and verified public pull requests. See the dated [snapshot and source data](docs/assets/profile-data.json). A [daily refresh workflow](.github/workflows/refresh-profile.yml) is configured to update the cards and tracker without external statistics-card services.

## Project previews

[Project evidence guide](PROJECTS.md) · [QueueLess social preview](docs/assets/queueless-preview.png) · [OpenSource Compass social preview](docs/assets/compass-preview.png) · [PhishGuard project preview](docs/assets/phishguard-preview.svg)

## Coding & contribution achievements

![Verified contribution milestones](docs/assets/milestones.svg)

[Automated public repository health](REPOSITORY_HEALTH.md) · [QueueLess walkthrough](https://github.com/bhumika-231206/QueueLess/blob/main/docs/demo-walkthrough.gif) · [Compass walkthrough](https://github.com/bhumika-231206/opensource-compass-v2/blob/main/docs/demo-walkthrough.gif)

[GitHub achievements](https://github.com/bhumika-231206?tab=achievements) · [LeetCode profile and current statistics](https://leetcode.com/u/DebugDiva07/) · [CodeChef](https://www.codechef.com/users/gold_sheep_63)

## Experience & education

**Analyst Intern — Advantrix Consulting LLP** | Dec 2026 – present  
Working on AI and product initiatives, procurement analytics, automation, and product-related problem-solving through TaskWalk.

**B.Tech, Computer Science and Engineering** | IIIT Vadodara – International Campus Diu  
[Object-Oriented Programming — Coursera Professional Certificate](https://coursera.org/verify/professional-cert/AH20ZMEJH8UF)

---

<div align="center">

Interested in applied ML, data science, and software engineering internship opportunities.

</div>
