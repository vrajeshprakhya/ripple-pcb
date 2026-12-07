# Training plan

Run independently of the blocked full HWE-Bench release.

1. Validate Ripple checkpoint loading and BF16 LoRA forward/backward on Modal; verify adapter reload numerically. Evaluate quantized inference separately and only use QLoRA if compatibility is demonstrated.
2. Establish frozen Ripple and tool-only baselines on accessible PCBSchemaGen suites before training.
3. Generate independent SKiDL-compatible circuit tasks and verified SFT trajectories; mask prompt tokens, track provenance, and compare against frozen model. Split by component/topology family and audit benchmark overlap.
4. Implement RLVR with isolated CPU verifier workers, bounded rollouts, and logged reward components. Use independent training circuits, not official benchmark graders/tasks as training rewards. Verify policy log probabilities and adapter synchronization before scaling.
5. Optional continued pretraining: use licensed independent domain corpora and matched checkpoint controls if observed knowledge gaps justify it.
6. Compare SFT, RL-only and SFT+RL on held-out suites with matched inference budgets. Select checkpoints using independent development data only.

No training runner is implemented yet. Do not assume generic QLoRA or RL frameworks support Ripple's custom architecture.
