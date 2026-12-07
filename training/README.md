# Training plan

1. Validate Ripple checkpoint loading and BF16 LoRA forward/backward on Modal; verify adapter reload numerically.
2. Build verified SFT trajectories, mask prompt tokens, and compare against the frozen model.
3. Implement RLVR with isolated CPU verifier workers, bounded rollouts, and logged reward components. Verify policy log probabilities and adapter synchronization before scaling.
4. Optional continued pretraining: use licensed independent domain corpora and matched checkpoint controls.

No training runner is implemented yet. Do not assume generic QLoRA or RL frameworks support Ripple's custom architecture.
