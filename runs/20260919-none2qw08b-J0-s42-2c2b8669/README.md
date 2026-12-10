# 20260919-none2qw08b-J0-s42-2c2b8669

**J0 matched CE control on D7r surface, depth, seed 42 -- TEST split**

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
| Seed | 42 |
| Recorded (UTC) | 2026-09-19T13:10:59+00:00 |

**Macro accuracy: 52.6%**  ·  invalid outputs: 0.3%

Constrained (closed types snapped to the answer space): **52.6%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 73.1% | 0.0% |
| identify_superlative | 2490 | 26.9% | 0.2% |
| left_right | 2470 | 72.2% | 0.0% |
| nearest_object | 2474 | 17.2% | 1.3% |
| relative_depth | 2471 | 73.7% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result seed replication (protocol §13, 2026-09-19). Seed is the only intended difference from the matching seed-17 J-grid row; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20260919-none2qw08b-J0-s42-2c2b8669/predictions.csv \
    --split test --model-name "J0 matched CE control on D7r surface, depth, seed 42 -- TEST split"
```
