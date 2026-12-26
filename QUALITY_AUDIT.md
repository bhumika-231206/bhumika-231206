# Repository quality audit

Reviewed 2026-12-26. Scope: public owner-created flagship projects (QueueLess and OpenSource Compass v2). Existing private projects and upstream forks are intentionally not changed by this audit. No test results are claimed from merely inspecting a workflow.

| Check | QueueLess | OpenSource Compass v2 |
| --- | --- | --- |
| CI | [Backend, frontend, containers](https://github.com/bhumika-231206/QueueLess/actions/workflows/ci.yml) | [Backend and frontend](https://github.com/bhumika-231206/opensource-compass-v2/actions/workflows/ci.yml) |
| Dependency controls | Hash-locked Python environments, npm lock and CI audit | Python lock, npm lock |
| Documentation | [Architecture diagrams](https://github.com/bhumika-231206/QueueLess/blob/main/docs/ARCHITECTURE_DIAGRAMS.md), model/dataset cards, changelog | [Architecture](https://github.com/bhumika-231206/opensource-compass-v2/blob/main/docs/architecture.md), API docs, [security policy](https://github.com/bhumika-231206/opensource-compass-v2/blob/main/SECURITY.md) |
| Demo evidence | Labeled synthetic scenarios and screenshots; no real-world validation | Labeled fixture screenshots and hosted application |
| Coverage | No verified published coverage metric | No verified published coverage metric |

Priority follow-ups: add useful contribution and issue templates; keep security reporting private; use conservative dependency update proposals; do not replace tested hash locks or publish unverified coverage. A separate code-scanning workflow should only be enabled after checking compatibility and execution limits. Existing tests and release evidence remain the authoritative record.
