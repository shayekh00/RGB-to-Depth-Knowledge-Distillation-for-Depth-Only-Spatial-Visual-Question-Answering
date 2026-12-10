# 20261209-qw9b2qw08b-JKDW3-s17-753957d0

**J-KD with lambda_kd 3.0, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JKDW3` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T14:18:02+00:00 |

**Macro accuracy: 54.7%**  ·  invalid outputs: 0.8%

Constrained (closed types snapped to the answer space): **54.7%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.9% | 0.0% |
| identify_superlative | 341 | 27.6% | 2.6% |
| left_right | 340 | 76.2% | 0.0% |
| nearest_object | 343 | 19.8% | 1.5% |
| relative_depth | 344 | 76.2% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JKDW3-s17-753957d0/predictions.csv \
    --split val --model-name "J-KD with lambda_kd 3.0, seed 17 -- VAL split"
```
