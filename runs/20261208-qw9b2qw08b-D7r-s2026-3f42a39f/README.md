# 20261208-qw9b2qw08b-D7r-s2026-3f42a39f

**D7r: CE + raw X-Token KD + contrastive feature alignment, depth, seed 2026 -- TEST split**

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
| Seed | 2026 |
| Recorded (UTC) | 2026-12-08T04:34:30+00:00 |

**Macro accuracy: 55.4%**  ·  invalid outputs: 0.5%

Constrained (closed types snapped to the answer space): **55.4%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 75.5% | 0.0% |
| identify_superlative | 2490 | 30.6% | 1.2% |
| left_right | 2470 | 75.3% | 0.0% |
| nearest_object | 2474 | 20.0% | 1.3% |
| relative_depth | 2471 | 75.3% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261208-qw9b2qw08b-D7r-s2026-3f42a39f/predictions.csv \
    --split test --model-name "D7r: CE + raw X-Token KD + contrastive feature alignment, depth, seed 2026 -- TEST split"
```
