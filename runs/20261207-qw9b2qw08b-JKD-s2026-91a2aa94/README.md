# 20261207-qw9b2qw08b-JKD-s2026-91a2aa94

**J-KD: CE + raw X-Token KD, depth, seed 2026 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JKD` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 2026 |
| Recorded (UTC) | 2026-12-07T19:21:38+00:00 |

**Macro accuracy: 54.8%**  ·  invalid outputs: 0.4%

Constrained (closed types snapped to the answer space): **54.8%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 74.9% | 0.0% |
| identify_superlative | 2490 | 28.9% | 0.9% |
| left_right | 2470 | 76.4% | 0.0% |
| nearest_object | 2474 | 18.6% | 0.8% |
| relative_depth | 2471 | 75.3% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-qw9b2qw08b-JKD-s2026-91a2aa94/predictions.csv \
    --split test --model-name "J-KD: CE + raw X-Token KD, depth, seed 2026 -- TEST split"
```
