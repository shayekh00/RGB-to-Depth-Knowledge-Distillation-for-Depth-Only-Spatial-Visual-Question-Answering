# 20261208-none2qw08b-J0G-s17-737c3950

**J0 with gradient depth encoding (depth, grad-magnitude, grad-orientation), seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `J0G` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `—` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-08T13:35:17+00:00 |

**Macro accuracy: 52.6%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **52.6%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 71.9% | 0.0% |
| identify_superlative | 2490 | 26.4% | 0.3% |
| left_right | 2470 | 73.8% | 0.0% |
| nearest_object | 2474 | 17.2% | 0.8% |
| relative_depth | 2471 | 73.5% | 0.1% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261208-none2qw08b-J0G-s17-737c3950/predictions.csv \
    --split test --model-name "J0 with gradient depth encoding (depth, grad-magnitude, grad-orientation), seed 17 -- TEST split"
```
