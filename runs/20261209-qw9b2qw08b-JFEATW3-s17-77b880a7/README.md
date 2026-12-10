# 20261209-qw9b2qw08b-JFEATW3-s17-77b880a7

**J-Feature with lambda_feature 3.0, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JFEATW3` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T05:32:05+00:00 |

**Macro accuracy: 57.1%**  ·  invalid outputs: 1.4%

Constrained (closed types snapped to the answer space): **57.2%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 75.0% | 0.0% |
| identify_superlative | 341 | 31.1% | 0.3% |
| left_right | 340 | 76.5% | 0.3% |
| nearest_object | 343 | 23.3% | 5.8% |
| relative_depth | 344 | 79.7% | 0.6% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JFEATW3-s17-77b880a7/predictions.csv \
    --split val --model-name "J-Feature with lambda_feature 3.0, seed 17 -- VAL split"
```
