PRIMARY SIDE (High Voltage Domain)          SECONDARY SIDE (Low Voltage Domain)
  ──────────────────────────────────          ───────────────────────────────────
  VIN (400V) ──[R1=1M]──┐                    OUTP ◄── u1[7]
                        ├── u1[2] (INP)      OUTN ◄── u1[6]
  GND1 ─────────[R2=1k]─┘                    (isolated from primary GND)
                        │ u1[3] (INN)
                        ▼
  AMC1350 (u1)  ── 8 V/V gain ──►
   VDD1 ◄── external supply
   GND1 ◄── external ground
   VDD2 ◄── external isolated supply
   GND2 ◄── external isolated ground
