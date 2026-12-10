# 20261209-qw9b2qw08b-JFEATW3-s17-8c160a6e

**J-Feature with lambda_feature 3.0, seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JFEATW3` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T05:56:10+00:00 |

**Macro accuracy: 54.6%**  ·  invalid outputs: 1.4%

Constrained (closed types snapped to the answer space): **54.7%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 73.5% | 0.0% |
| identify_superlative | 2490 | 29.1% | 0.4% |
| left_right | 2470 | 74.4% | 0.2% |
| nearest_object | 2474 | 19.7% | 5.8% |
| relative_depth | 2471 | 76.2% | 0.6% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JFEATW3-s17-8c160a6e/predictions.csv \
    --split test --model-name "J-Feature with lambda_feature 3.0, seed 17 -- TEST split"
```
