from skidl import *

# ============================================================
# Nets
# ============================================================
vin   = Net("VIN")       # 400V high-voltage input
tap   = Net("TAP")       # Divider tap (≈26.4V)
vdd1  = Net("VDD1")      # Primary-side isolated supply (external)
gnd1  = Net("GND1")      # Primary-side ground (external)
vdd2  = Net("VDD2")      # Secondary-side isolated supply (external)
gnd2  = Net("GND2")      # Secondary-side ground (external)
outp  = Net("OUTP")      # Isolated differential output +
outn  = Net("OUTN")      # Isolated differential output -

# ============================================================
# Resistor divider: 400V -> 26.4V (ratio 360k / (5.1M + 360k))
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

r1 = R_0805(value="5.1M")   # Top resistor
r2 = R_0805(value="360k")   # Bottom resistor

vin += r1[1]
r1[2] += tap
tap += r2[1]
r2[2] += gnd1

# ============================================================
# Isolated amplifier: AMC1350 (gain = 1/8)
# ============================================================
u1 = Part("test", "AMC1350", footprint="test:AMC1350")

u1[1] += vdd1       # VDD1  - primary supply
u1[2] += tap        # INP   - sense +
u1[3] += gnd1       # INN   - sense -
u1[4] += gnd1       # GND1  - primary ground
u1[5] += gnd2       # GND2  - secondary ground
u1[6] += outn       # OUTN  - output -
u1[7] += outp       # OUTP  - output +
u1[8] += vdd2       # VDD2  - secondary supply

# ============================================================
# Decoupling capacitors (100nF) on both supply pairs
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")   # Primary-side decoupling
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")   # Secondary-side decoupling
c2[1] += vdd2
c2[2] += gnd2

ERC()
