### Hi, I'm kr1xh

I build machine-learning systems from first principles and contribute to scientific and ML infrastructure in open source: CERN's ROOT, Kubeflow, and the sktime ecosystem.

### Projects

**[gpt-from-scratch](https://github.com/kr1xh/gpt-from-scratch)** · [live demo](https://kr1xh.github.io/gpt-from-scratch/) · [report](https://github.com/kr1xh/gpt-from-scratch/blob/main/REPORT.md)
An autograd engine and a modern GPT written from scratch in NumPy, checked against PyTorch to float rounding, with ten measured studies run on a laptop CPU:
- A Llama-style block (RoPE, SwiGLU) beats GPT-2's by 0.27 bits per character.
- Muon beats AdamW by 0.20 bits in 58% of the steps, and groks modular addition 3–8× sooner.
- An n-gram draft makes speculative decoding 2.2–2.6× faster with the target's exact output.
- int8 weights cost nothing. The model runs in the browser from 838 KB of them.
- Some answers are negative: no induction heads even after 3× more training, and a mixture of experts that doesn't measurably win at equal active size.

**[keystroke-acoustics](https://github.com/kr1xh/keystroke-acoustics)**
Replicating an acoustic keyboard side-channel attack: which key was pressed, from the sound alone (mel-spectrograms and a CNN). In progress.

**[insta-second-brain](https://github.com/kr1xh/insta-second-brain)**
Turns saved Instagram folders into a searchable Obsidian second brain, with local reel analysis (OCR and Whisper).

### Open source

Merged:
- **[ROOT](https://github.com/root-project/root)** (CERN):
  - [#24183](https://github.com/root-project/root/pull/24183): TTree uses the counter of the same object for variable-size arrays.
  - [#24155](https://github.com/root-project/root/pull/24155): fixed `RNTupleReader::Show()` for cardinality fields.
  - [#23474](https://github.com/root-project/root/pull/23474): fixed integer division in `TMath::IsInside`.
- **[Kubeflow Notebooks](https://github.com/kubeflow/notebooks)**: [#1380](https://github.com/kubeflow/notebooks/pull/1380), reconciliation guards for Workspace state.
- **[cpersist](https://github.com/Mher-DeLight/cpersist)**: [#10](https://github.com/Mher-DeLight/cpersist/pull/10) save-file magic header, [#7](https://github.com/Mher-DeLight/cpersist/pull/7) removed the SaveManager singleton.
- **[Agronaut](https://github.com/Rekin226/Agronaut)**: [#93](https://github.com/Rekin226/Agronaut/pull/93), a headless CLI for Design and Optimize.

In review:
- [Kubeflow Pipelines](https://github.com/kubeflow/pipelines/pulls?q=is%3Apr+author%3Akr1xh): retry budgets for runtime RPCs, replay-safe artifact writes, and run-termination and MLflow fixes.
- [sktime/skpro](https://github.com/sktime/skpro/pulls?q=is%3Apr+author%3Akr1xh) and [skbase](https://github.com/sktime/skbase/pulls?q=is%3Apr+author%3Akr1xh): distribution consistency tests, and a tag-cache fix.
- [SHAP](https://github.com/shap/shap/pulls?q=is%3Apr+author%3Akr1xh): dependence plots on narwhals, for Polars input.
