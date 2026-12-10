# 20260919-qw9b2qw08b-JKD-s42-5a643196

**J-KD: CE + raw X-Token KD, depth, seed 42 -- VAL split**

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
| Seed | 42 |
| Recorded (UTC) | 2026-09-19T16:12:51+00:00 |

**Macro accuracy: 54.1%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **54.1%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 72.2% | 0.0% |
| identify_superlative | 341 | 27.6% | 0.3% |
| left_right | 340 | 76.2% | 0.0% |
| nearest_object | 343 | 18.4% | 0.6% |
| relative_depth | 344 | 76.2% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20260919-qw9b2qw08b-JKD-s42-5a643196/predictions.csv \
    --split val --model-name "J-KD: CE + raw X-Token KD, depth, seed 42 -- VAL split"
```
