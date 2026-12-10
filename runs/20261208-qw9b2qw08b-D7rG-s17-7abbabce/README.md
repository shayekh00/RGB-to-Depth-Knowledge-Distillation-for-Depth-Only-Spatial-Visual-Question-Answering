# 20261208-qw9b2qw08b-D7rG-s17-7abbabce

**D7r with gradient depth encoding, seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `D7rG` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-08T19:29:19+00:00 |

**Macro accuracy: 55.0%**  ·  invalid outputs: 0.4%

Constrained (closed types snapped to the answer space): **55.0%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 73.8% | 0.0% |
| identify_superlative | 2490 | 28.0% | 1.0% |
| left_right | 2470 | 77.1% | 0.0% |
| nearest_object | 2474 | 20.0% | 0.9% |
| relative_depth | 2471 | 76.0% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261208-qw9b2qw08b-D7rG-s17-7abbabce/predictions.csv \
    --split test --model-name "D7r with gradient depth encoding, seed 17 -- TEST split"
```
