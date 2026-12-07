# Verification

The initial RC verifier is analytic only. Next: generate fixed test harnesses, run ngspice with timeouts in isolated workers, parse measurements, and add KiCad ERC and datasheet-derived constraints. Never allow candidate designs to modify test harnesses. SPICE success alone is not proof of board correctness.

Use independent training circuits for RLVR, with structured checks for connectivity, pin constraints, operating limits and dynamic behavior where supported. Start with SKiDL-compatible outputs and validated adapters; resolve SPICE models explicitly and track their licenses. Keep official benchmark graders isolated for evaluation only. Reproduce PCBSchemaGen reference grading before scoring Ripple. For the public HWE-Bench example, compare any ngspice port against original LTspice results before claiming equivalence; otherwise report port results separately.
