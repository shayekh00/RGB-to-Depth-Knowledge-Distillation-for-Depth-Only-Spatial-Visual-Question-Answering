# 20261210-qw9b2qw08b-D7rDT-s17-8cd0a164

**D7r with a depth-input teacher (replicated depth for both teacher caches), seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `D7rDT` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-10T09:43:05+00:00 |

**Macro accuracy: 50.7%**  ·  invalid outputs: 0.8%

Constrained (closed types snapped to the answer space): **50.7%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 64.8% | 0.0% |
| identify_superlative | 341 | 26.1% | 1.8% |
| left_right | 340 | 68.8% | 0.0% |
| nearest_object | 343 | 19.8% | 2.0% |
| relative_depth | 344 | 74.1% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result depth-input-teacher control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261210-qw9b2qw08b-D7rDT-s17-8cd0a164/predictions.csv \
    --split val --model-name "D7r with a depth-input teacher (replicated depth for both teacher caches), seed 17 -- VAL split"
```
