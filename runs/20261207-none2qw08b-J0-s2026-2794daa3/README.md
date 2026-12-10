# 20261207-none2qw08b-J0-s2026-2794daa3

**J0 matched CE control on D7r surface, depth, seed 2026 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `J0` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `—` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 2026 |
| Recorded (UTC) | 2026-12-07T15:11:19+00:00 |

**Macro accuracy: 54.4%**  ·  invalid outputs: 0.1%

Constrained (closed types snapped to the answer space): **54.4%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 72.2% | 0.0% |
| identify_superlative | 341 | 29.6% | 0.0% |
| left_right | 340 | 72.6% | 0.0% |
| nearest_object | 343 | 21.0% | 0.6% |
| relative_depth | 344 | 76.5% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-none2qw08b-J0-s2026-2794daa3/predictions.csv \
    --split val --model-name "J0 matched CE control on D7r surface, depth, seed 2026 -- VAL split"
```
