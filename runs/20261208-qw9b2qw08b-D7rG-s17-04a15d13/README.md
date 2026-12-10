# 20261208-qw9b2qw08b-D7rG-s17-04a15d13

**D7r with gradient depth encoding, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `D7rG` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-08T19:04:41+00:00 |

**Macro accuracy: 56.1%**  ·  invalid outputs: 0.4%

Constrained (closed types snapped to the answer space): **56.1%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.6% | 0.0% |
| identify_superlative | 341 | 30.2% | 0.9% |
| left_right | 340 | 77.4% | 0.0% |
| nearest_object | 343 | 22.7% | 1.2% |
| relative_depth | 344 | 76.5% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261208-qw9b2qw08b-D7rG-s17-04a15d13/predictions.csv \
    --split val --model-name "D7r with gradient depth encoding, seed 17 -- VAL split"
```
