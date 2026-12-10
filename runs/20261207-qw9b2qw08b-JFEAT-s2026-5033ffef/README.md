# 20261207-qw9b2qw08b-JFEAT-s2026-5033ffef

**J-Feature: CE + contrastive feature alignment, depth, seed 2026 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JFEAT` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 2026 |
| Recorded (UTC) | 2026-12-07T23:00:38+00:00 |

**Macro accuracy: 55.2%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **55.2%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.3% | 0.0% |
| identify_superlative | 341 | 29.6% | 0.0% |
| left_right | 340 | 75.9% | 0.0% |
| nearest_object | 343 | 22.2% | 0.9% |
| relative_depth | 344 | 75.3% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-qw9b2qw08b-JFEAT-s2026-5033ffef/predictions.csv \
    --split val --model-name "J-Feature: CE + contrastive feature alignment, depth, seed 2026 -- VAL split"
```
