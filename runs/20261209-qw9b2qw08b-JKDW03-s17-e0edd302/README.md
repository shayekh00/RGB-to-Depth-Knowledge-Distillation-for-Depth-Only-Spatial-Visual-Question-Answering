# 20261209-qw9b2qw08b-JKDW03-s17-e0edd302

**J-KD with lambda_kd 0.3, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JKDW03` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T17:36:59+00:00 |

**Macro accuracy: 55.6%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **55.6%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.0% | 0.0% |
| identify_superlative | 341 | 27.6% | 0.9% |
| left_right | 340 | 74.4% | 0.0% |
| nearest_object | 343 | 22.4% | 0.3% |
| relative_depth | 344 | 80.5% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JKDW03-s17-e0edd302/predictions.csv \
    --split val --model-name "J-KD with lambda_kd 0.3, seed 17 -- VAL split"
```
