# Per-Token Loss is a Biased Multilingual Training Objective

This project tests a specific hypothesis: in multilingual pretraining, standard per-token cross-entropy can systematically disadvantage languages with higher tokenizer fertility. If a language is split into more subword tokens, the model receives more token-level gradient steps for the same semantic content, but each step is normalized in a way that can hide or distort the true difficulty of the example.

The practical question is whether a fertility-aware objective gives a cleaner training signal and reduces the downstream gap for high-fertility, low-resource languages.

## How I understand the project

The experiment should isolate the loss function, not the data or tokenizer.

- Same multilingual corpus mix across all runs.
- One shared tokenizer trained on the full mix.
- Same model size, sequence length, batch size, optimizer, and total compute.
- Only the loss normalization changes.

The main comparison is between:

- Baseline: standard per-token cross-entropy.
- Normalized: per-character, per-source-token, or other fertility-aware normalization.
- Ablation: soft interpolation with $\alpha \in [0, 1]$.

## What we want to measure

The target outcome is not just lower loss. We want to know whether the objective changes multilingual behavior in a measurable way.

- Downstream accuracy per language on benchmarks such as XNLI, Belebele, and SIB-200.
- Calibration by language, especially ECE and Brier score.
- Fertility-performance correlation: do high-fertility languages benefit more from normalization?
- Gap reduction: does the performance spread shrink when the loss is fertility-aware?

## How to start

The recommended first implementation order is:

1. Lock the language list and corpus source list.
2. Build a small alignment/cleaning step for the multilingual parallel data.
3. Train the shared SentencePiece tokenizer and verify vocabulary, special tokens, and fertility statistics.
4. Convert corpora into fixed-length token blocks with one shared tokenizer.
5. Implement two training modes in the same model codepath: per-token baseline and fertility-aware normalization.
6. Run a smoke test on 1-2 languages and a tiny model before scaling to the full 10-language setting.
7. Add evaluation scripts for accuracy and calibration, then run the fertility correlation analysis.

## Suggested first milestones

- Milestone 1: data contract and tokenizer contract are defined.
- Milestone 2: one smoke-test training run works end to end.
- Milestone 3: baseline and normalized runs are numerically comparable.
- Milestone 4: per-language evaluation tables and plots are generated.
- Milestone 5: robustness and alpha-sweep experiments are added.

## Directory layout

```text
Per-Token Loss is a Biased Multilingual Training Objective/
├── configs/
│   └── robustness/
├── data/
│   └── tokenized/
├── eval_data/
├── eval_results/
├── figures/
├── outputs/
├── scripts/
│   └── robustness/
├── server_scripts/
├── tokenizers/
└── robustness_training_plan/
```

## Notes

- Keep one shared tokenizer across all runs to isolate the effect of the loss.
- Keep compute, steps, batch size, and block size matched across conditions.
- Store run-specific configs, logs, and summaries under `outputs/`.
- Keep raw corpora, tokenized blocks, checkpoints, and evaluation outputs separate so each stage is reproducible.

## Minimal working plan

If you want the smallest viable version first, do this:

1. Use one parallel corpus and three languages only.
2. Train one shared tokenizer.
3. Train two tiny models with identical seeds and compute budgets.
4. Compare validation loss, calibration, and one downstream task.
5. Expand to the full language set only after the pipeline is stable.
