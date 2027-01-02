# Maintenance runbook

Reviewed 2027-01-02. This guide is independent of any AI assistant subscription. It covers public personal repositories and upstream contribution maintenance, not secrets or personal correspondence.

## Weekly checklist

1. Review the [public PR tracker](../OPEN_SOURCE_TRACKER.md) and check the latest discussion on each actively reviewed PR. Prioritize human feedback, reproducible failures and stale drafts; do not open new PRs until current review work is under control.
2. Read the [latest workflow evidence](../REPOSITORY_HEALTH.md). A passed workflow does not prove security, generalization or correctness outside its tests.
3. For upstream changes, check the contribution guide, reproduce against the exact PR head, add focused regression tests, run prescribed checks, and describe actual results and limitations transparently. Never bypass contributor agreements or maintainer approval.
4. Review dependency proposals individually; avoid automatic merges or paid runners.
5. Preserve reproducible scripts, test commands, release notes and aggregate evidence in the appropriate repository. Keep private datasets, credentials, local monitoring inputs and unpublished model files outside tracked folders.

## Flagship projects

| Project | Evidence | Maintenance |
| --- | --- | --- |
| [QueueLess](https://github.com/bhumika-231206/QueueLess) | Simulation research, model card, clean-checkout CI | Follow the [README](https://github.com/bhumika-231206/QueueLess#readme); preserve frozen research splits and distinguish cap-15 synthetic predictions from observed real-world waits. |
| [DriftGuard](https://github.com/bhumika-231206/DriftGuard) | Controlled synthetic and real-dataset perturbation studies | Follow the [independent maintenance guide](https://github.com/bhumika-231206/DriftGuard/blob/main/docs/MAINTENANCE.md); never publish private monitoring inputs. |
| [ML Research Lab](https://github.com/bhumika-231206/ml-research-lab) | 11 controlled studies, two real-data benchmarks | Follow the [independent maintenance guide](https://github.com/bhumika-231206/ml-research-lab/blob/main/docs/MAINTENANCE.md); use held-out evidence and preserve caveats. |

## Profile automation

The [refresh workflow](../.github/workflows/refresh-profile.yml) runs daily on a standard public GitHub-hosted runner and uses the repository-provided GitHub token. It refreshes public contribution data and the curated workflow-health report; no paid API or personal token is required. GitHub may pause schedules after prolonged inactivity, or delay runs. Check the Actions tab periodically.

Offline verification from a clean profile-repository checkout:

```sh
python3 scripts/refresh_profile.py --snapshot
python3 -m unittest discover -s tests -v
```

Offline rendering uses the dated checked-in data and does not refresh current workflow statuses. The live workflow records the timestamp and linked run evidence. Never commit tokens or export private PR metadata.

## Next development priorities

- Resolve verified review findings before starting new upstream work.
- Preserve stable releases and evidence rather than adding untested features.
- Improve real-world validation and monitoring assumptions in the three flagship research projects only when suitable authorized data and a predeclared evaluation protocol are available.
- Keep public contribution claims linked to merged PRs; distinguish measured tests, reported checks and independently verified outcomes.
