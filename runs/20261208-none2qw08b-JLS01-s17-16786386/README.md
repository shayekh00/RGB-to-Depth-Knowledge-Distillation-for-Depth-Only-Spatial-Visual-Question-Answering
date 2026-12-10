# 20261208-none2qw08b-JLS01-s17-16786386

**J0 with CE label smoothing 0.1, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JLS01` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `—` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-08T23:32:48+00:00 |

**Macro accuracy: 55.2%**  ·  invalid outputs: 0.6%

Constrained (closed types snapped to the answer space): **55.5%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 75.6% | 0.0% |
| identify_superlative | 341 | 27.0% | 0.3% |
| left_right | 340 | 74.4% | 2.1% |
| nearest_object | 343 | 21.0% | 0.6% |
| relative_depth | 344 | 77.9% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261208-none2qw08b-JLS01-s17-16786386/predictions.csv \
    --split val --model-name "J0 with CE label smoothing 0.1, seed 17 -- VAL split"
```
