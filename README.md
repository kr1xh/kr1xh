<!-- Sections marked AUTO are rewritten hourly by .github/workflows/readme.yml -->
<div align="center">

# kr1xh

ML from first principles · open-source contributor

[GitHub](https://github.com/kr1xh) · [gpt-from-scratch demo](https://kr1xh.github.io/gpt-from-scratch/) · [Report](https://github.com/kr1xh/gpt-from-scratch/blob/main/REPORT.md)

</div>

<!--SUMMARY:START-->
Correctness work in scientific and ML infrastructure: data I/O and numerics in C++, failure handling in ML pipeline backends, and property tests that catch silent errors. **7 merged upstream PRs** across 4 projects, plus **9 issues filed** upstream.
<!--SUMMARY:END-->

I learn machine learning by building it: an autograd engine, a GPT, its optimizers and its inference tricks, each measured on a laptop CPU. Upstream, I fix bugs in CERN's ROOT, Kubeflow and the sktime ecosystem, each starting from a test that fails before the fix.

## Upstream work

<!--UPSTREAM:START-->
| Project | PRs | Focus |
| --- | --- | --- |
| [ROOT (CERN)](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Aroot-project/root) | 3 merged | I/O correctness in TTree and RNTuple, and integer arithmetic in TMath.<br><sub>Latest: <a href="https://github.com/root-project/root/pull/24183">#24183</a> — [tree] Use the counter of the same object for variable-size arrays</sub> |
| [Mher-DeLight/cpersist](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3AMher-DeLight/cpersist) | 2 merged | Save-file format and API design in a C++ persistence library.<br><sub>Latest: <a href="https://github.com/Mher-DeLight/cpersist/pull/10">#10</a> — Add magic header to save files</sub> |
| [Kubeflow Notebooks](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Akubeflow/notebooks) | 1 merged | Reconciliation guards in the Workspace controller's state derivation.<br><sub>Latest: <a href="https://github.com/kubeflow/notebooks/pull/1380">#1380</a> — fix: add reconciliation guards to Workspace state derivation</sub> |
| [Rekin226/Agronaut](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3ARekin226/Agronaut) | 1 merged | A headless CLI for the design and optimisation engine.<br><sub>Latest: <a href="https://github.com/Rekin226/Agronaut/pull/93">#93</a> — Add headless CLI for Design and Optimize</sub> |
| [Kubeflow Pipelines](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Akubeflow/pipelines) | 5 open | Backend reliability: retry budgets for runtime RPCs, replay-safe artifact writes, run cancellation and MLflow sync.<br><sub>Open: <a href="https://github.com/kubeflow/pipelines/pull/15988">#15988</a> — fix(backend): re-terminate the Workflow of a canceling run on report. Fixes #14322</sub> |
| [sktime / skpro](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Asktime/skpro) | 2 open | Property tests that check every distribution's moments against its own samples.<br><sub>Open: <a href="https://github.com/sktime/skpro/pull/1280">#1280</a> — [ENH] energy vs sample consistency test in `TestAllDistributions`</sub> |
| [SHAP](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Ashap/shap) | 1 open | Polars input for dependence plots through narwhals.<br><sub>Open: <a href="https://github.com/shap/shap/pull/5302">#5302</a> — ENH: Migrate dependence plots to narwhals for Polars input</sub> |
| [sktime / skbase](https://github.com/search?type=pullrequests&q=author%3Akr1xh%20type%3Apr%20repo%3Asktime/skbase) | 1 open | A tag and config cache that handed out shared mutable values.<br><sub>Open: <a href="https://github.com/sktime/skbase/pull/623">#623</a> — [BUG] return copies of mutable tag and config values from the class flag cache</sub> |
<!--UPSTREAM:END-->

## Open PRs

Live snapshot of open pull requests in upstream repos (auto-refreshed).

<!--OPENPRS:START-->
- [sktime/skpro#1280](https://github.com/sktime/skpro/pull/1280) — [ENH] energy vs sample consistency test in `TestAllDistributions`
- [kubeflow/pipelines#15988](https://github.com/kubeflow/pipelines/pull/15988) — fix(backend): re-terminate the Workflow of a canceling run on report. Fixes #14322
- [kubeflow/pipelines#15899](https://github.com/kubeflow/pipelines/pull/15899) — fix(backend): retry OnRunEnd when MLflow config resolution fails transiently. Fixes #15782
- [sktime/skpro#1242](https://github.com/sktime/skpro/pull/1242) — [ENH] mean vs sample-mean consistency test to `TestAllDistributions`
- [sktime/skbase#623](https://github.com/sktime/skbase/pull/623) — [BUG] return copies of mutable tag and config values from the class flag cache
- [shap/shap#5302](https://github.com/shap/shap/pull/5302) — ENH: Migrate dependence plots to narwhals for Polars input
- [kubeflow/pipelines#14824](https://github.com/kubeflow/pipelines/pull/14824) — feat(backend): bound runtime RPC calls with method-aware retry budgets. Fixes #14422
- [kubeflow/pipelines#14662](https://github.com/kubeflow/pipelines/pull/14662) — feat(api): make runtime artifact writes replay-safe. Part of #14423
- [kubeflow/pipelines#14230](https://github.com/kubeflow/pipelines/pull/14230) — fix(backend): fail run creation on plugin runtime env injection failure. Fixes #14179
<!--OPENPRS:END-->

## Issues filed

<!--ISSUES:START-->
- [sktime/skpro#1274](https://github.com/sktime/skpro/issues/1274) — [ENH] add an energy vs sample consistency check to TestAllDistributions
- [kubeflow/pipelines#15997](https://github.com/kubeflow/pipelines/issues/15997) — bug(sdk): nested ParallelFor over a dict field of an input or task-output loop fails to compile with dsl.If inside
- [kubeflow/pipelines#15989](https://github.com/kubeflow/pipelines/issues/15989) — bug(backend): converge a CANCELING run whose Workflow termination was never applied
- [YoppaV/instagram-mcp#3](https://github.com/YoppaV/instagram-mcp/issues/3) — `get_saved_collections` returns `[]`: collections connection moved under `data.viewer`
- [sktime/skpro#1239](https://github.com/sktime/skpro/issues/1239) — [ENH] add a mean vs sample-mean consistency check to TestAllDistributions
- [sktime/skbase#620](https://github.com/sktime/skbase/issues/620) — [BUG] `get_class_tags` / `get_tags` return cached list values by reference since 1.1.0
- [kubeflow/pipelines#15783](https://github.com/kubeflow/pipelines/issues/15783) — feat(backend): add leader election to the persistence agent so it can run more than one replica
- [kubeflow/pipelines#15782](https://github.com/kubeflow/pipelines/issues/15782) — bug(backend): MLflow terminal sync treats a transient Kubernetes error as permanent and leaves the parent run open
- [kubeflow/pipelines#15770](https://github.com/kubeflow/pipelines/issues/15770) — feat(backend): durable cleanup of plugin resources when run creation fails
<!--ISSUES:END-->

## Projects

- **[gpt-from-scratch](https://github.com/kr1xh/gpt-from-scratch)**: an autograd engine and a modern GPT written from scratch in NumPy, checked against PyTorch to float rounding, with ten measured studies on a laptop CPU. A Llama-style block beats GPT-2's by 0.27 bits per character. Muon beats AdamW by 0.20 bits and groks modular addition 3–8× sooner. An n-gram draft makes speculative decoding 2.2–2.6× faster. The int8 model runs in the browser. Built from [18 papers (2017–2026)](https://github.com/kr1xh/gpt-from-scratch#papers-behind-it), with each paper's claim re-measured here. Grokfast and induction heads didn't hold up at this size. [Live](https://kr1xh.github.io/gpt-from-scratch/)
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
<sub>Auto-updated 2026-11-30 03:26 UTC · <a href=".github/workflows/readme.yml">workflow</a></sub>
<!--FOOTER:END-->
