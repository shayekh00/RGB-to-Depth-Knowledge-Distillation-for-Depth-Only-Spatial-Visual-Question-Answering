# 20261209-none2qw08b-JLS01-s17-13aab94a

**J0 with CE label smoothing 0.1, seed 17 -- TEST split**

| Field | Value |
|---|---|
| Recipe | `JLS01` |
| Status | **CONFIRMATORY** |
| Split | `test` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `—` |
| Inference modality | `depth` |
| Distillation mode | `none` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T00:16:54+00:00 |

**Macro accuracy: 52.9%**  ·  invalid outputs: 0.4%

Constrained (closed types snapped to the answer space): **53.1%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 2558 | 72.6% | 0.0% |
| identify_superlative | 2490 | 26.8% | 0.2% |
| left_right | 2470 | 72.5% | 0.9% |
| nearest_object | 2474 | 18.5% | 0.5% |
| relative_depth | 2471 | 74.1% | 0.3% |

Reference baselines on this split (macro): chance 30.3%, random 30.4%, majority 33.1%, question_only 34.9%

## Notes

Reviewer-requested post-result control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-none2qw08b-JLS01-s17-13aab94a/predictions.csv \
    --split test --model-name "J0 with CE label smoothing 0.1, seed 17 -- TEST split"
```
