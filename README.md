![Bhumika Gupta — Applied Machine Learning and Data Science](docs/assets/banner.svg)

## 👋 Hi, I'm Bhumika!

I'm a second-year **Computer Science and Engineering** student at **IIIT Vadodara – International Campus Diu**. I build Python applications and study how well machine learning models work when the data changes.

**Portfolio** · [bhumika-231206.github.io](https://bhumika-231206.github.io/)

- 💼 **Analyst Intern at Advantrix Consulting LLP** — I work on procurement analytics and automation for TaskWalk.
- 🌱 **Currently learning** how to measure uncertainty in predictions, spot data leakage and evaluate models on unfamiliar data.
- 🧩 **Outside ML**, I enjoy solving algorithm problems, debugging unfamiliar code and writing tests that catch recurring bugs.

## 🌍 Featured open-source merges

| Merged pull request | My contribution |
| --- | --- |
| [**Microsoft FLAML #1781**](https://github.com/microsoft/FLAML/pull/1781) | Fixed `AutoML.predict` so token classification returns one list of labels per input, even when sequences have different lengths. |
| [**Ads Ranking Pipeline #13**](https://github.com/HridaySainathuni/ads-ranking-pipeline/pull/13) | Logged the exact probability of showing each ad in each slot and added off-policy evaluation with IPS, SNIPS and doubly robust estimators. |
| [**CSPGen #61**](https://github.com/cspgen/cspgen/pull/61) | Removed clues to graph partitions from vertex IDs and ordering. Added a generator for harder bipartite vertex-cover problems. |

<!-- PR-SUMMARY:START -->
As of 2026-12-30, GitHub lists **46 merged public external PRs across 43 upstream repositories**, **28 open non-draft PRs**, **10 drafts**, and **6 closed without merge**.
<!-- PR-SUMMARY:END -->

[Contribution case studies](CONTRIBUTIONS.md) · [PR tracker](OPEN_SOURCE_TRACKER.md) · [Monthly reports](MONTHLY_REPORTS.md)

## 🚀 Featured projects

### [QueueLess](https://github.com/bhumika-231206/QueueLess) · Predicting wait times

How much can a queue tell us about the next customer's wait? I ran **700 simulations** to generate **97,238 observations** and compared simple estimates with random forest and XGBoost models.

On queue configurations held out for testing, XGBoost reduced the average absolute error from **1.05 minutes to 0.56 minutes** compared with the historical baseline. The prediction target was wait time capped at 15 minutes. All results come from simulated queues.

[Interactive showcase](https://bhumika-231206.github.io/QueueLess/) · [Research report](https://github.com/bhumika-231206/QueueLess/blob/main/docs/PHASE3D_REPORT.md) · [Model card](https://github.com/bhumika-231206/QueueLess/blob/main/docs/MODEL_CARD.md)

### [DriftGuard](https://github.com/bhumika-231206/DriftGuard) · Monitoring ML models

A change in incoming data doesn't always mean a model is getting worse. I built a local dashboard that tracks **data drift, missing measurements and prediction quality** separately, even when the correct labels arrive later.

I tested those distinctions with 50 simulated batches and controlled changes to two real datasets.

[Methodology](https://github.com/bhumika-231206/DriftGuard/blob/main/docs/METHODOLOGY.md) · [Evaluation results](https://github.com/bhumika-231206/DriftGuard/blob/main/examples/advanced/realdata.json)

### PhishGuard · Explaining phishing warnings

I built a local tool that checks **URLs, email text and QR codes** for signs of phishing without opening the destination. It combines a machine learning model with rules that explain which features triggered a warning.

The public demo replays fixed examples. A low score doesn't guarantee a link is safe.

[Try the demo](https://phishguard-bhumika-demo.expertcanal16.chatgpt.site) · [Project preview](docs/assets/phishguard-preview.svg)

### [OpenSource Compass](https://github.com/bhumika-231206/opensource-compass-v2) · Finding issues to work on

I built Compass to help contributors decide where to start. It ranks GitHub issues using repository and issue details, **explains each recommendation** and lets contributors save issues, take notes and track their progress in a private workspace.

[Explore the app](https://opensource-compass-v2.onrender.com/) · [How ranking works](https://github.com/bhumika-231206/opensource-compass-v2/blob/main/docs/discovery-api.md)

## 🔬 ML Research Lab

In [ML Research Lab](https://github.com/bhumika-231206/ml-research-lab), I explore questions that come up while building these projects. How much can data leakage inflate a score? When a model says it’s 80% confident, is it right about 80% of the time?

The lab includes **11 controlled studies and two real-data benchmarks** across 130 repeatable trials. I share the experiment setup, raw results and a dashboard so others can reproduce the comparisons.

[Browse experiments](https://github.com/bhumika-231206/ml-research-lab/tree/main/results) · [Research notes](research/README.md) · [Project gallery](PROJECTS.md)

## 🛠️ Technical skills

**Languages**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white) ![SQL](https://img.shields.io/badge/SQL-4169E1?style=flat-square&logo=postgresql&logoColor=white) ![C++](https://img.shields.io/badge/C%2B%2B-00599C?style=flat-square&logo=cplusplus&logoColor=white) ![Java](https://img.shields.io/badge/Java-ED8B00?style=flat-square&logo=openjdk&logoColor=white)

**Machine learning & data science**

![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white) ![pandas](https://img.shields.io/badge/pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white) ![Jupyter](https://img.shields.io/badge/Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white)

**Web development & tooling**

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white) ![React](https://img.shields.io/badge/React-087EA4?style=flat-square&logo=react&logoColor=white) ![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white) ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) ![Git](https://img.shields.io/badge/Git-F05032?style=flat-square&logo=git&logoColor=white) ![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=flat-square&logo=pytest&logoColor=white) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)

## 📈 GitHub activity

![Daily GitHub contributions over the last 60 days](docs/assets/activity.svg)

<details>
<summary>More activity and contribution breakdowns</summary>

![Merged contributions by technical domain](docs/assets/domains.svg)

![Animated GitHub contribution history](docs/assets/snake.svg)

</details>

## 🤝 Let's connect

I'm open to **internships in applied ML, data science and software engineering**. If you're working on model evaluation or tools for open-source contributors, I'd love to hear about it.

<div align="center">

[![GitHub](https://img.shields.io/badge/GitHub-bhumika--231206-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/bhumika-231206?tab=repositories)
[![LeetCode](https://img.shields.io/badge/LeetCode-DebugDiva07-FFA116?style=flat-square&logo=leetcode&logoColor=black)](https://leetcode.com/u/DebugDiva07/)
[![CodeChef](https://img.shields.io/badge/CodeChef-gold__sheep__63-5B4638?style=flat-square&logo=codechef&logoColor=white)](https://www.codechef.com/users/gold_sheep_63)
[![Email](https://img.shields.io/badge/Email-Contact_me-EA4335?style=flat-square&logo=gmail&logoColor=white)](mailto:bgupta122306@gmail.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Bhumika_Gupta-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/bhumika-gupta-6668a4380/)

</div>
