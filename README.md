<!-- Sections marked AUTO are rewritten hourly by .github/workflows/readme.yml -->
<div align="center">

# kr1xh

ML from first principles · open-source contributor

[GitHub](https://github.com/kr1xh) · [LinkedIn](https://www.linkedin.com/in/kr1xh/) · [Leetcode](https://leetcode.com/u/6EAupwFmnc/)

</div>

<!--SUMMARY:START-->
Correctness work in scientific and ML infrastructure: data I/O and numerics in C++, failure handling in ML pipeline backends, and property tests that catch silent errors. **18 merged upstream PRs** across 8 projects, plus **16 issues filed** upstream.
<!--SUMMARY:END-->

I learn machine learning by building it: an autograd engine, a GPT, its optimizers and its inference tricks, each measured on a laptop CPU. Upstream, I fix bugs in CERN's ROOT, Kubeflow and the sktime ecosystem, each starting from a test that fails before the fix.

## Upstream work

<!--UPSTREAM:START-->
| Project | PRs | Focus |
| --- | --- | --- |
| [Kubeflow Pipelines](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Akubeflow/pipelines) | 8 merged · 2 open | Backend reliability: retry budgets for runtime RPCs, replay-safe artifact writes, run cancellation and MLflow sync.<br><sub>Latest: <a href="https://github.com/kubeflow/pipelines/pull/16136">#16136</a> — fix(backend): keep plugin parents open until a lost run's outcome is known. Fixes #16111</sub> |
| [ROOT (CERN)](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Aroot-project/root) | 3 merged · 1 open | I/O correctness in TTree and RNTuple, and integer arithmetic in TMath.<br><sub>Latest: <a href="https://github.com/root-project/root/pull/24183">#24183</a> — [tree] Use the counter of the same object for variable-size arrays</sub> |
| [Mher-DeLight/cpersist](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3AMher-DeLight/cpersist) | 2 merged | Save-file format and API design in a C++ persistence library.<br><sub>Latest: <a href="https://github.com/Mher-DeLight/cpersist/pull/10">#10</a> — Add magic header to save files</sub> |
| [kubeflow/internal-acls](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Akubeflow/internal-acls) | 1 merged | Membership request for kr1xh<br><sub>Latest: <a href="https://github.com/kubeflow/internal-acls/pull/994">#994</a> — Membership request for kr1xh</sub> |
| [Kubeflow Notebooks](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Akubeflow/notebooks) | 1 merged | Reconciliation guards in the Workspace controller's state derivation.<br><sub>Latest: <a href="https://github.com/kubeflow/notebooks/pull/1380">#1380</a> — fix: add reconciliation guards to Workspace state derivation</sub> |
| [Rekin226/Agronaut](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3ARekin226/Agronaut) | 1 merged | A headless CLI for the design and optimisation engine.<br><sub>Latest: <a href="https://github.com/Rekin226/Agronaut/pull/93">#93</a> — Add headless CLI for Design and Optimize</sub> |
| [sktime/sktime](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Asktime/sktime) | 1 merged | [ENH] golden output tests for `TiRex2Forecaster`<br><sub>Latest: <a href="https://github.com/sktime/sktime/pull/12109">#12109</a> — [ENH] golden output tests for `TiRex2Forecaster`</sub> |
| [sktime/sktime-mcp](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Asktime/sktime-mcp) | 1 merged | fix: resolve file:// URIs with a drive letter on Windows<br><sub>Latest: <a href="https://github.com/sktime/sktime-mcp/pull/599">#599</a> — fix: resolve file:// URIs with a drive letter on Windows</sub> |
| [sktime / skpro](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Asktime/skpro) | 4 open | Property tests that check every distribution's moments against its own samples.<br><sub>Open: <a href="https://github.com/sktime/skpro/pull/1298">#1298</a> — [ENH] var vs sample consistency test in `TestAllDistributions`</sub> |
| [SHAP](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Ashap/shap) | 1 open | Polars input for dependence plots through narwhals.<br><sub>Open: <a href="https://github.com/shap/shap/pull/5302">#5302</a> — ENH: Migrate dependence plots to narwhals for Polars input</sub> |
| [sktime / skbase](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Asktime/skbase) | 1 open | A tag and config cache that handed out shared mutable values.<br><sub>Open: <a href="https://github.com/sktime/skbase/pull/623">#623</a> — [BUG] return copies of mutable tag and config values from the class flag cache</sub> |
<!--UPSTREAM:END-->

## Open PRs

Live snapshot of open pull requests in upstream repos (auto-refreshed).

<!--OPENPRS:START-->
- [kubeflow/pipelines#16724](https://github.com/kubeflow/pipelines/pull/16724) — test(backend): cover lost write responses and replay through the runtime client
- [kubeflow/pipelines#16683](https://github.com/kubeflow/pipelines/pull/16683) — fix(backend): retry the plugin parent of an adopted recurring run at its terminal report
- [root-project/root#24608](https://github.com/root-project/root/pull/24608) — [ntuple] Import leaf count arrays inside leaf lists
- [sktime/skpro#1298](https://github.com/sktime/skpro/pull/1298) — [ENH] var vs sample consistency test in `TestAllDistributions`
- [sktime/skpro#1296](https://github.com/sktime/skpro/pull/1296) — [BUG] `energy` is infinite where the mean is not finite
- [sktime/skpro#1280](https://github.com/sktime/skpro/pull/1280) — [ENH] energy vs sample consistency test in `TestAllDistributions`
- [sktime/skpro#1242](https://github.com/sktime/skpro/pull/1242) — [ENH] mean vs sample-mean consistency test to `TestAllDistributions`
- [sktime/skbase#623](https://github.com/sktime/skbase/pull/623) — [BUG] return copies of mutable tag and config values from the class flag cache
- [shap/shap#5302](https://github.com/shap/shap/pull/5302) — ENH: Migrate dependence plots to narwhals for Polars input
<!--OPENPRS:END-->

## Issues filed

<!--ISSUES:START-->
- [kubeflow/pipelines#16360](https://github.com/kubeflow/pipelines/issues/16360) — bug(backend): the MLflow parent of an adopted recurring run stays open when MLflow is down during adoption
- [kubeflow/pipelines#16272](https://github.com/kubeflow/pipelines/issues/16272) — chore(testing): cover lost write responses and replay through the runtime client
- [kubeflow/pipelines#16114](https://github.com/kubeflow/pipelines/issues/16114) — feat(backend): add runtime API disruption tests for the runtime client (restart, hang, cancel)
- [sktime/skpro#1297](https://github.com/sktime/skpro/issues/1297) — [ENH] add a var vs sample consistency check to `TestAllDistributions`
- [kubeflow/pipelines#16111](https://github.com/kubeflow/pipelines/issues/16111) — bug(backend): run creation closes the MLflow parent run while its Workflow is still running
- [sktime/skpro#1291](https://github.com/sktime/skpro/issues/1291) — [BUG] `energy` of `Alpha`, `Cauchy`, `HalfCauchy` and `Levy` is finite and random although it is infinite, so `CRPS` is wrong and can be negative
- [kubeflow/pipelines#16107](https://github.com/kubeflow/pipelines/issues/16107) — feat(backend): deduplicate repeated CreateArtifact deliveries by operation_id
- [sktime/skpro#1274](https://github.com/sktime/skpro/issues/1274) — [ENH] add an energy vs sample consistency check to TestAllDistributions
- [kubeflow/pipelines#15997](https://github.com/kubeflow/pipelines/issues/15997) — bug(sdk): nested ParallelFor over a dict field of an input or task-output loop fails to compile with dsl.If inside
- [kubeflow/pipelines#15989](https://github.com/kubeflow/pipelines/issues/15989) — bug(backend): converge a CANCELING run whose Workflow termination was never applied
<!--ISSUES:END-->

## Projects

- **[gpt-from-scratch](https://github.com/kr1xh/gpt-from-scratch)**: an autograd engine and a modern GPT written from scratch in NumPy, checked against PyTorch to float rounding, with ten measured studies on a laptop CPU. A Llama-style block beats GPT-2's by 0.27 bits per character. Muon beats AdamW by 0.20 bits and groks modular addition 3–8× sooner. An n-gram draft makes speculative decoding 2.2–2.6× faster. The int8 model runs in the browser. Built from [18 papers (2017–2026)](https://github.com/kr1xh/gpt-from-scratch#papers-behind-it), with each paper's claim re-measured here. Grokfast and induction heads didn't hold up at this size. [Live](https://kr1xh.github.io/gpt-from-scratch/)
- **[connect4-zero](https://github.com/kr1xh/connect4-zero)**: an AlphaZero-style Connect Four player trained by self-play on a laptop CPU. Connect Four is solved, so a from-scratch C++ solver grades every move it makes against perfect play, on a benchmark of 3,500 labelled positions. Four studies, a [report](https://github.com/kr1xh/connect4-zero/blob/main/REPORT.md) and a [page where you play the net in your browser](https://kr1xh.github.io/connect4-zero/). At 2 and 4 simulations a move, Gumbel search trains a net with 10 to 40 points more accuracy than PUCT.
- **[keystroke-acoustics](https://github.com/kr1xh/keystroke-acoustics)**: replicating an acoustic keyboard side-channel attack, which key was pressed from the sound alone (mel-spectrograms and a CNN). In progress.
- **[insta-second-brain](https://github.com/kr1xh/insta-second-brain)**: turns saved Instagram folders into a searchable Obsidian second brain, with local reel analysis (OCR and Whisper).

## Stats

<p align="center">
  <img src="https://img.shields.io/github/issues-search?query=author%3Akr1xh+type%3Apr+is%3Amerged+-user%3Akr1xh&label=merged%20upstream&color=2EA043&style=for-the-badge&labelColor=0D1117" alt="merged upstream"/>
  <img src="https://img.shields.io/github/issues-search?query=author%3Akr1xh+type%3Apr+is%3Aopen+-user%3Akr1xh&label=open&color=A855F7&style=for-the-badge&labelColor=0D1117" alt="open PRs"/>
  <img src="https://img.shields.io/github/issues-search?query=author%3Akr1xh+type%3Aissue+-user%3Akr1xh&label=issues%20filed&color=F97316&style=for-the-badge&labelColor=0D1117" alt="issues filed"/>
  <img src="https://img.shields.io/github/followers/kr1xh?label=followers&style=for-the-badge&color=22D3EE&labelColor=0D1117&logo=github" alt="followers"/>
</p>

## Tools

Python · NumPy · PyTorch · C++ · Go · JavaScript · Kubernetes · pytest · Git · GitHub Actions

---

<!--FOOTER:START-->
<sub>Auto-updated 2026-12-22 19:27 UTC · <a href=".github/workflows/readme.yml">workflow</a></sub>
<!--FOOTER:END-->
