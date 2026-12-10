# 20260919-qw9b2qw08b-JFEAT-s42-5d426fc5

**J-Feature: CE + contrastive feature alignment, depth, seed 42 -- VAL split**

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
| Seed | 42 |
| Recorded (UTC) | 2026-09-19T20:28:26+00:00 |

**Macro accuracy: 55.6%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **55.8%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.6% | 0.0% |
| identify_superlative | 341 | 26.1% | 0.0% |
| left_right | 340 | 75.3% | 0.6% |
| nearest_object | 343 | 22.4% | 0.6% |
| relative_depth | 344 | 80.8% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20260919-qw9b2qw08b-JFEAT-s42-5d426fc5/predictions.csv \
    --split val --model-name "J-Feature: CE + contrastive feature alignment, depth, seed 42 -- VAL split"
```
