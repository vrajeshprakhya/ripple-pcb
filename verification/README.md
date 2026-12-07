# Verification

The initial RC verifier is analytic only. Next: generate fixed test harnesses, run ngspice with timeouts in isolated workers, parse measurements, and add KiCad ERC and datasheet-derived constraints. Never allow candidate designs to modify test harnesses. SPICE success alone is not proof of board correctness.
