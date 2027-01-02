# Upstream maintenance snapshot — 2027-01-02

This is a dated snapshot of public GitHub metadata, not a real-time mergeability or required-check guarantee. For current statuses, see the [automated tracker](../OPEN_SOURCE_TRACKER.md) and each PR. No private repositories, messages, credentials, or local artifacts are included.

## Inventory

- 52 merged external PRs across 49 upstream repositories.
- 63 open external PRs (53 non-draft and 10 draft), 6 closed without merge.
- Head-commit pull_request workflow runs: 42 PRs with action_required, 14 with successful observed runs, 6 without observed runs, 1 with failure. Action required is not equivalent to a code failure; check approval and upstream runner requirements. Results do not include every possible external status check or branch-protection requirement.
- Ten PRs reporting non-mergeable (could require syncing upstream; verify current state before modifying a branch).

## Planned work

1. Check the non-mergeable PRs for conflicts and competing fixes, starting with non-drafts that already passed observed checks (Graphistry, SymPy, CoverWhy). Reproduce and test every change against its current head.
2. Review maintainer feedback and signed contributor requirements. Distinguish new requests from stale notifications that already have a subsequent correction. Do not automatically sign agreements, request paid review, or bypass maintainer approval.
3. Review draft PRs against the upstream acceptance criteria; mark ready only when the required evidence is available.
4. Review dependency-update proposals in owner repositories individually. Preserve frozen experimental environments until reproducibility is checked.
5. Verify releases, local demos and reproducibility scripts; keep private datasets, models, and personal notes out of public commits.

## Current open PRs

| PR | State | GitHub mergeable | Head-commit Actions status |
| --- | --- | --- | --- |
| [google-deepmind/rlax#211](https://github.com/google-deepmind/rlax/pull/211) | Non-draft | Yes | Action required |
| [NowDataLab/NowEDA#325](https://github.com/NowDataLab/NowEDA/pull/325) | Non-draft | Yes | Observed runs passed |
| [NowDataLab/NowEDA#326](https://github.com/NowDataLab/NowEDA/pull/326) | Non-draft | Yes | Observed runs passed |
| [NowDataLab/NowEDA#323](https://github.com/NowDataLab/NowEDA/pull/323) | Non-draft | Yes | Observed runs passed |
| [NowDataLab/NowEDA#324](https://github.com/NowDataLab/NowEDA/pull/324) | Non-draft | Yes | Observed runs passed |
| [NowDataLab/NowEDA#321](https://github.com/NowDataLab/NowEDA/pull/321) | Non-draft | Yes | Observed runs passed |
| [NowDataLab/NowEDA#322](https://github.com/NowDataLab/NowEDA/pull/322) | Non-draft | Yes | Observed runs passed |
| [NowDataLab/NowEDA#319](https://github.com/NowDataLab/NowEDA/pull/319) | Non-draft | Yes | Observed runs passed |
| [iamdadzilla/courier#97](https://github.com/iamdadzilla/courier/pull/97) | Non-draft | Yes | Action required |
| [sktime/skpro#1565](https://github.com/sktime/skpro/pull/1565) | Non-draft | Yes | Action required |
| [weaviate/weaviate-python-client#2372](https://github.com/weaviate/weaviate-python-client/pull/2372) | Non-draft | Yes | Action required |
| [InternLM/lmdeploy#5594](https://github.com/InternLM/lmdeploy/pull/5594) | Non-draft | Yes | Action required |
| [pytorch/audio#4257](https://github.com/pytorch/audio/pull/4257) | Non-draft | Yes | Action required |
| [apple/coremltools#2988](https://github.com/apple/coremltools/pull/2988) | Non-draft | Yes | No observed runs |
| [sima-neat/qat#47](https://github.com/sima-neat/qat/pull/47) | Non-draft | Yes | No observed runs |
| [automl/ConfigSpace#455](https://github.com/automl/ConfigSpace/pull/455) | Non-draft | Yes | Action required |
| [lenskit/lkpy#1309](https://github.com/lenskit/lkpy/pull/1309) | Draft | Yes | Observed runs passed |
| [Krushil-Dhankecha/mlclean#68](https://github.com/Krushil-Dhankecha/mlclean/pull/68) | Non-draft | Yes | Action required |
| [havakv/pycox#198](https://github.com/havakv/pycox/pull/198) | Non-draft | Yes | Action required |
| [scikit-learn-contrib/metric-learn#373](https://github.com/scikit-learn-contrib/metric-learn/pull/373) | Non-draft | Yes | Action required |
| [serge-sans-paille/pythran#2504](https://github.com/serge-sans-paille/pythran/pull/2504) | Non-draft | Yes | Action required |
| [microsoft/onnxruntime#35175](https://github.com/microsoft/onnxruntime/pull/35175) | Non-draft | No | Action required |
| [m-bain/whisperX#1566](https://github.com/m-bain/whisperX/pull/1566) | Non-draft | Yes | Action required |
| [pyg-team/pytorch_geometric#11022](https://github.com/pyg-team/pytorch_geometric/pull/11022) | Non-draft | Yes | Action required |
| [tryolabs/norfair#343](https://github.com/tryolabs/norfair/pull/343) | Non-draft | Yes | Action required |
| [OpenAgentHQ/openagent-eval#603](https://github.com/OpenAgentHQ/openagent-eval/pull/603) | Non-draft | Yes | Action required |
| [rasbt/mlxtend#1374](https://github.com/rasbt/mlxtend/pull/1374) | Non-draft | Yes | Observed runs passed |
| [Tmwonder1/evalkit-dev#14](https://github.com/Tmwonder1/evalkit-dev/pull/14) | Non-draft | Yes | Action required |
| [scikit-learn-contrib/MAPIE#1019](https://github.com/scikit-learn-contrib/MAPIE/pull/1019) | Non-draft | Yes | Observed runs passed |
| [graphistry/pygraphistry#2980](https://github.com/graphistry/pygraphistry/pull/2980) | Non-draft | No | Observed runs passed |
| [Tmwonder1/evalkit-dev#12](https://github.com/Tmwonder1/evalkit-dev/pull/12) | Draft | Yes | Action required |
| [explosion/srsly#137](https://github.com/explosion/srsly/pull/137) | Non-draft | Yes | Action required |
| [jejjohnson/rbig#174](https://github.com/jejjohnson/rbig/pull/174) | Non-draft | Yes | Action required |
| [autogluon/autogluon#6173](https://github.com/autogluon/autogluon/pull/6173) | Non-draft | Yes | Action required |
| [sgl-project/sglang#62223](https://github.com/sgl-project/sglang/pull/62223) | Non-draft | Yes | Action required |
| [dask/dask-ml#1039](https://github.com/dask/dask-ml/pull/1039) | Non-draft | Yes | Action required |
| [unslothai/unsloth#27357](https://github.com/unslothai/unsloth/pull/27357) | Draft | No | No observed runs |
| [facebookresearch/Kats#361](https://github.com/facebookresearch/Kats/pull/361) | Non-draft | Yes | No observed runs |
| [benfred/implicit#773](https://github.com/benfred/implicit/pull/773) | Non-draft | Yes | Action required |
| [CamDavidsonPilon/lifelines#1778](https://github.com/CamDavidsonPilon/lifelines/pull/1778) | Non-draft | Yes | Action required |
| [odota/core#3028](https://github.com/odota/core/pull/3028) | Non-draft | No | Action required |
| [NVIDIA/TransformerEngine#4205](https://github.com/NVIDIA/TransformerEngine/pull/4205) | Draft | Yes | Action required |
| [Comfy-Org/ComfyUI#18728](https://github.com/Comfy-Org/ComfyUI/pull/18728) | Non-draft | Yes | Action required |
| [facebookresearch/faiss#6194](https://github.com/facebookresearch/faiss/pull/6194) | Non-draft | No | Action required |
| [deepchem/deepchem#5392](https://github.com/deepchem/deepchem/pull/5392) | Non-draft | Yes | Action required |
| [tryolabs/norfair#341](https://github.com/tryolabs/norfair/pull/341) | Non-draft | Yes | Action required |
| [NVIDIA/TensorRT-LLM#24744](https://github.com/NVIDIA/TensorRT-LLM/pull/24744) | Draft | Yes | Action required |
| [microsoft/onnxruntime#35008](https://github.com/microsoft/onnxruntime/pull/35008) | Draft | No | Action required |
| [apache/tvm#21352](https://github.com/apache/tvm/pull/21352) | Draft | Yes | Action required |
| [ray-project/ray#69443](https://github.com/ray-project/ray/pull/69443) | Non-draft | Yes | No observed runs |
| [skelf-labs/obuka#59](https://github.com/skelf-labs/obuka/pull/59) | Draft | Yes | Observed runs passed |
| [mazino2d/caketool#87](https://github.com/mazino2d/caketool/pull/87) | Non-draft | Yes | Action required |
| [0xjacobzhao-byte/pantheon-research-lab#22](https://github.com/0xjacobzhao-byte/pantheon-research-lab/pull/22) | Non-draft | Yes | Action required |
| [MahadevMetre/kubesentry#6](https://github.com/MahadevMetre/kubesentry/pull/6) | Non-draft | Yes | Action required |
| [OMPATHAKOP/creator-skills#16](https://github.com/OMPATHAKOP/creator-skills/pull/16) | Non-draft | Yes | Action required |
| [teamavenisdigital-bot/avenis-linkcheck#3](https://github.com/teamavenisdigital-bot/avenis-linkcheck/pull/3) | Non-draft | Yes | Action required |
| [shoubhitroy-create/coverwhy#18](https://github.com/shoubhitroy-create/coverwhy/pull/18) | Non-draft | No | Observed runs passed |
| [docling-project/docling-core#979](https://github.com/docling-project/docling-core/pull/979) | Non-draft | Yes | Action required |
| [pytorch/pytorch#210349](https://github.com/pytorch/pytorch/pull/210349) | Draft | No | Action required |
| [sympy/sympy#31863](https://github.com/sympy/sympy/pull/31863) | Non-draft | No | Observed runs passed |
| [boto/boto3#4893](https://github.com/boto/boto3/pull/4893) | Draft | No | Action required |
| [huggingface/datasets#8962](https://github.com/huggingface/datasets/pull/8962) | Non-draft | Yes | Failure |
| [3b1b/manim#2558](https://github.com/3b1b/manim/pull/2558) | Non-draft | Yes | No observed runs |

See also [maintenance runbook](MAINTENANCE_RUNBOOK.md).

## Follow-up verification — 2027-01-02

This section supersedes only the affected rows above; the inventory remains the original dated snapshot.

- [Graphistry #2980](https://github.com/graphistry/pygraphistry/pull/2980) and [CoverWhy #18](https://github.com/shoubhitroy-create/coverwhy/pull/18) were updated on their existing fork branches and now report mergeable. Graphistry's Polars lane passed 908 and 223 tests in two phases, lint and type checks passed; the broader GFQL attempt did not complete. CoverWhy's focused regression suite passed 103 tests; full-suite results are not claimed.
- SymPy #31863, ONNX Runtime #35175 and #35008, FAISS #6194, OpenDota #3028, PyTorch #210349, Boto3 #4893 reported mergeable on recheck without needing commits. Mergeability is distinct from approvals and CI.
- [Unsloth #27357](https://github.com/unslothai/unsloth/pull/27357) remains a non-mergeable draft. The latest upstream Studio tree has changed 28 of the 33 contribution paths with known prior/current blobs. Reconcile against current main, verify TypeScript and tests before modifying the PR, and keep the existing head preserved.
- [RLax #211](https://github.com/google-deepmind/rlax/pull/211) is awaiting Google CLA completion; the contributor must complete the applicable agreement. Do not bypass this check.
- Courier #97, skpro #1565, Weaviate #2372 and QAT #47 already have subsequent revisions addressing their observed review feedback. Hugging Face Datasets #8962 has expired approval-dependent CI runs and an existing maintainer rerun request. Do not duplicate requests or assume code failure from a run that did not start.

### Verified merged contributions

- [AI Voice Deepfake Detector #207](https://github.com/mohamadar77/ai-voice-deepfake-detector/pull/207)
- [ChatWith-Government #27](https://github.com/ChatWith-Technologies/ChatWith-Government/pull/27)
- [FeatLens #66](https://github.com/turhancan97/FeatLens/pull/66)
- [FeatRS #855](https://github.com/featrs/featrs/pull/855)

### Flagship project verification

- DriftGuard: 32 local unit tests, exact synthetic benchmark reproduction, advanced evidence tolerance verified; [updated CI succeeded](https://github.com/bhumika-231206/DriftGuard/actions/runs/53304772378). Public-only workflow guards, concurrency and [maintenance documentation](https://github.com/bhumika-231206/DriftGuard/blob/main/docs/MAINTENANCE.md) added.
- ML Research Lab: 31 local tests, 130 trials across 13 studies, 186 metric comparisons verified. The [updated workflow](https://github.com/bhumika-231206/ml-research-lab/actions/runs/53304895594) adds syntax checks for both dashboards and requires a functioning browser for the interactive smoke test; consult the run for its outcome. The local browser executable was unavailable, so no local interactive pass is claimed. See [maintenance documentation](https://github.com/bhumika-231206/ml-research-lab/blob/main/docs/MAINTENANCE.md).
- QueueLess: [clean checkout CI](https://github.com/bhumika-231206/QueueLess/actions/runs/51982043943), [documentation](https://github.com/bhumika-231206/QueueLess/actions/runs/51982043971), and [CodeQL](https://github.com/bhumika-231206/QueueLess/actions/runs/52319058791) succeeded at main commit `3b3e7e02`. Existing Windows workflow and locked research artifacts preserved; no fresh local test execution claimed.
