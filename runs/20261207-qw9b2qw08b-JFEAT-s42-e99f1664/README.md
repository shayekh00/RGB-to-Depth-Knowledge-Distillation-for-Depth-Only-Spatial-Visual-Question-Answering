# 20261207-qw9b2qw08b-JFEAT-s42-e99f1664

**J-Feature: CE + contrastive feature alignment, depth, seed 42 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JFEAT` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 42 |
| Recorded (UTC) | 2026-12-07T06:19:52+00:00 |

**Macro accuracy: 54.3%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **54.4%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 73.5% | 0.0% |
| identify_superlative | 2490 | 27.3% | 0.1% |
| left_right | 2470 | 75.2% | 0.6% |
| nearest_object | 2474 | 19.6% | 0.5% |
| relative_depth | 2471 | 75.9% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-qw9b2qw08b-JFEAT-s42-e99f1664/predictions.csv \
    --split test --model-name "J-Feature: CE + contrastive feature alignment, depth, seed 42 -- TEST split"
```
