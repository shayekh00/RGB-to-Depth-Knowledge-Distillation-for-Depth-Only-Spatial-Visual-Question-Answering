# 20261209-qw9b2qw08b-JKDT2-s17-927952fe

**J-KD with KD temperature 2.0, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JKDT2` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-09T22:48:14+00:00 |

**Macro accuracy: 55.4%**  ·  invalid outputs: 1.3%

Constrained (closed types snapped to the answer space): **55.4%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.3% | 0.0% |
| identify_superlative | 341 | 30.2% | 3.5% |
| left_right | 340 | 77.4% | 0.0% |
| nearest_object | 343 | 21.0% | 3.2% |
| relative_depth | 344 | 75.3% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result KD-temperature control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261209-qw9b2qw08b-JKDT2-s17-927952fe/predictions.csv \
    --split val --model-name "J-KD with KD temperature 2.0, seed 17 -- VAL split"
```
