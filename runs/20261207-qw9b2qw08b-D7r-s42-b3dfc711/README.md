# 20261207-qw9b2qw08b-D7r-s42-b3dfc711

**D7r: CE + raw X-Token KD + contrastive feature alignment, depth, seed 42 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `D7r` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 42 |
| Recorded (UTC) | 2026-12-07T10:58:50+00:00 |

**Macro accuracy: 54.7%**  ·  invalid outputs: 0.4%

Constrained (closed types snapped to the answer space): **54.7%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 75.3% | 0.0% |
| identify_superlative | 2490 | 27.4% | 1.1% |
| left_right | 2470 | 75.5% | 0.0% |
| nearest_object | 2474 | 20.6% | 0.7% |
| relative_depth | 2471 | 74.7% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-qw9b2qw08b-D7r-s42-b3dfc711/predictions.csv \
    --split test --model-name "D7r: CE + raw X-Token KD + contrastive feature alignment, depth, seed 42 -- TEST split"
```
