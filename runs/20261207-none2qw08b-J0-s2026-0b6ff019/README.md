# 20261207-none2qw08b-J0-s2026-0b6ff019

**J0 matched CE control on D7r surface, depth, seed 2026 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `J0` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `—` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 2026 |
| Recorded (UTC) | 2026-12-07T15:34:59+00:00 |

**Macro accuracy: 52.7%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **52.7%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 73.8% | 0.0% |
| identify_superlative | 2490 | 26.6% | 0.1% |
| left_right | 2470 | 71.7% | 0.0% |
| nearest_object | 2474 | 16.5% | 0.7% |
| relative_depth | 2471 | 74.7% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261207-none2qw08b-J0-s2026-0b6ff019/predictions.csv \
    --split test --model-name "J0 matched CE control on D7r surface, depth, seed 2026 -- TEST split"
```
