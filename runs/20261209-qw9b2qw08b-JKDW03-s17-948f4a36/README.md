# 20261209-qw9b2qw08b-JKDW03-s17-948f4a36

**J-KD with lambda_kd 0.3, seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JKDW03` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T18:00:44+00:00 |

**Macro accuracy: 53.5%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **53.5%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 71.9% | 0.0% |
| identify_superlative | 2490 | 26.6% | 0.4% |
| left_right | 2470 | 74.8% | 0.0% |
| nearest_object | 2474 | 19.3% | 0.5% |
| relative_depth | 2471 | 75.0% | 0.1% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JKDW03-s17-948f4a36/predictions.csv \
    --split test --model-name "J-KD with lambda_kd 0.3, seed 17 -- TEST split"
```
