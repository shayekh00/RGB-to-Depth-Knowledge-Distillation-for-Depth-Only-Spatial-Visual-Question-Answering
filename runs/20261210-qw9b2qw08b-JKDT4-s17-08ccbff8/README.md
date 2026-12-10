# 20261210-qw9b2qw08b-JKDT4-s17-08ccbff8

**J-KD with KD temperature 4.0, seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JKDT4` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-10T04:25:02+00:00 |

**Macro accuracy: 52.4%**  ·  invalid outputs: 1.4%

Constrained (closed types snapped to the answer space): **52.4%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 74.6% | 0.0% |
| identify_superlative | 2490 | 24.2% | 3.9% |
| left_right | 2470 | 74.1% | 0.0% |
| nearest_object | 2474 | 17.2% | 3.2% |
| relative_depth | 2471 | 72.0% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result KD-temperature control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261210-qw9b2qw08b-JKDT4-s17-08ccbff8/predictions.csv \
    --split test --model-name "J-KD with KD temperature 4.0, seed 17 -- TEST split"
```
