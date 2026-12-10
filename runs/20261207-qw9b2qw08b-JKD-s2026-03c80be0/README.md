# 20261207-qw9b2qw08b-JKD-s2026-03c80be0

**J-KD: CE + raw X-Token KD, depth, seed 2026 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JKD` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 2026 |
| Recorded (UTC) | 2026-12-07T18:57:52+00:00 |

**Macro accuracy: 55.3%**  ·  invalid outputs: 0.3%

Constrained (closed types snapped to the answer space): **55.3%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 70.7% | 0.0% |
| identify_superlative | 341 | 30.5% | 0.6% |
| left_right | 340 | 78.2% | 0.0% |
| nearest_object | 343 | 22.4% | 1.2% |
| relative_depth | 344 | 74.7% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-qw9b2qw08b-JKD-s2026-03c80be0/predictions.csv \
    --split val --model-name "J-KD: CE + raw X-Token KD, depth, seed 2026 -- VAL split"
```
