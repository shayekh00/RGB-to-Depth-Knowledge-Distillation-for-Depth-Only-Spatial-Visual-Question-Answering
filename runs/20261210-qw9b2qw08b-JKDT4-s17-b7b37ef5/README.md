# 20261210-qw9b2qw08b-JKDT4-s17-b7b37ef5

**J-KD with KD temperature 4.0, seed 17 -- VAL split**

| Field | Value |
|---|---|
| Recipe | `JKDT4` |
| Status | **CONFIRMATORY** |
| Split | `val` |
| Student model | `Qwen/Qwen3.5-0.8B` |
| Teacher model | `Qwen/Qwen3.5-9B` |
| Inference modality | `depth` |
| Distillation mode | `xtoken` |
| Prompt style | `terse` |
| Seed | 17 |
| Recorded (UTC) | 2026-12-10T04:01:04+00:00 |

**Macro accuracy: 54.3%**  ·  invalid outputs: 1.0%

Constrained (closed types snapped to the answer space): **54.3%** — unchanged, so the model already complies

| Type | n | accuracy | invalid |
|---|---:|---:|---:|
| existence | 352 | 73.6% | 0.0% |
| identify_superlative | 341 | 30.8% | 2.6% |
| left_right | 340 | 73.8% | 0.0% |
| nearest_object | 343 | 18.1% | 2.6% |
| relative_depth | 344 | 75.3% | 0.0% |

Reference baselines on this split (macro): chance 30.3%, random 29.9%, majority 33.5%, question_only 33.7%

## Notes

Reviewer-requested post-result KD-temperature control (protocol §13, 2026-12-08). Single seed 17. Exactly one declared factor differs from the matched seed-17 J-grid reference; selected by validation macro before exactly one frozen-test evaluation.

## Reproduce

```bash
python evaluate.py --predictions runs/pilot/20261210-qw9b2qw08b-JKDT4-s17-b7b37ef5/predictions.csv \
    --split val --model-name "J-KD with KD temperature 4.0, seed 17 -- VAL split"
```
