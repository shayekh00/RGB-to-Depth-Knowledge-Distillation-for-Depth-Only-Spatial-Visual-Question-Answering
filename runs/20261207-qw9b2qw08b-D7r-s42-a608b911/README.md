# 20261207-qw9b2qw08b-D7r-s42-a608b911

**D7r: CE + raw X-Token KD + contrastive feature alignment, depth, seed 42 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `D7r` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 42 |
| Recorded (UTC) | 2026-12-07T10:35:14+00:00 |

**Macro accuracy: 55.0%**  ·  invalid outputs: 0.5%

Constrained (closed types snapped to the answer space): **55.0%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.0% | 0.0% |
| identify_superlative | 341 | 25.5% | 0.6% |
| left_right | 340 | 77.6% | 0.0% |
| nearest_object | 343 | 21.0% | 1.7% |
| relative_depth | 344 | 77.9% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-qw9b2qw08b-D7r-s42-a608b911/predictions.csv \
    --split val --model-name "D7r: CE + raw X-Token KD + contrastive feature alignment, depth, seed 42 -- VAL split"
```
