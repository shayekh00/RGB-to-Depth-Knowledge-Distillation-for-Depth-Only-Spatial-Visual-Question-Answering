# 20261208-none2qw08b-J0G-s17-9472698d

**J0 with gradient depth encoding (depth, grad-magnitude, grad-orientation), seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `J0G` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `—` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-08T13:10:39+00:00 |

**Macro accuracy: 52.8%**  ·  invalid outputs: 0.2%

Constrained (closed types snapped to the answer space): **52.8%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 68.2% | 0.0% |
| identify_superlative | 341 | 28.4% | 0.0% |
| left_right | 340 | 72.1% | 0.0% |
| nearest_object | 343 | 18.1% | 0.9% |
| relative_depth | 344 | 77.3% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261208-none2qw08b-J0G-s17-9472698d/predictions.csv \
    --split val --model-name "J0 with gradient depth encoding (depth, grad-magnitude, grad-orientation), seed 17 -- VAL split"
```
