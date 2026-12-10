# 20261209-qw9b2qw08b-JFEATW03-s17-fcc55cd5

**J-Feature with lambda_feature 0.3, seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JFEATW03` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T09:29:32+00:00 |

**Macro accuracy: 54.3%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **54.3%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 72.0% | 0.0% |
| identify_superlative | 2490 | 28.1% | 0.1% |
| left_right | 2470 | 74.9% | 0.0% |
| nearest_object | 2474 | 20.0% | 0.7% |
| relative_depth | 2471 | 76.4% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JFEATW03-s17-fcc55cd5/predictions.csv \
    --split test --model-name "J-Feature with lambda_feature 0.3, seed 17 -- TEST split"
```
