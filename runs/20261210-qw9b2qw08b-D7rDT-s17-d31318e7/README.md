# 20261210-qw9b2qw08b-D7rDT-s17-d31318e7

**D7r with a depth-input teacher (replicated depth for both teacher caches), seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `D7rDT` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-10T10:06:43+00:00 |

**Macro accuracy: 48.6%**  ·  invalid outputs: 1.2%

Constrained (closed types snapped to the answer space): **48.6%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 68.7% | 0.0% |
| identify_superlative | 2490 | 21.5% | 3.2% |
| left_right | 2470 | 68.1% | 0.0% |
| nearest_object | 2474 | 15.5% | 3.0% |
| relative_depth | 2471 | 69.0% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result depth-input-teacher control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261210-qw9b2qw08b-D7rDT-s17-d31318e7/predictions.csv \
    --split test --model-name "D7r with a depth-input teacher (replicated depth for both teacher caches), seed 17 -- TEST split"
```
