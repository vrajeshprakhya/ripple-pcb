from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vin   = Net("VIN")      # 400 V high-voltage input
vdd1  = Net("VDD1")     # Primary-side supply (external)
gnd1  = Net("GND1")     # Primary-side ground (external)
vdd2  = Net("VDD2")     # Secondary-side supply (external)
gnd2  = Net("GND2")     # Secondary-side ground (external)
outp  = Net("OUTP")     # Isolated differential output +
outn  = Net("OUTN")     # Isolated differential output -

# ------------------------------------------------------------------
# Passive component templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Voltage divider: 400 V -> ~0.4 V
#   R1 = 1 MΩ (top), R2 = 1 kΩ (bottom)
#   V_INP = 400 * 1k / (1M + 1k) ≈ 0.4 V
# ------------------------------------------------------------------
r1 = R_0805(value="1M")
r2 = R_0805(value="1k")

vin  += r1[1]
r1[2] += r2[1]
r2[2] += gnd1

# ------------------------------------------------------------------
# AMC1350 isolated amplifier (gain = 8 V/V)
#   Differential input: INP - INN = 0.4 V -> output = 3.2 V diff
# ------------------------------------------------------------------
u1 = Part("test", "AMC1350", footprint="test:AMC1350")
u1[1] += vdd1      # VDD1
u1[2] += r2[1]     # INP  (divided voltage)
u1[3] += gnd1      # INN  (primary ground)
u1[4] += gnd1      # GND1
u1[5] += gnd2      # GND2
u1[6] += outn      # OUTN
u1[7] += outp      # OUTP
u1[8] += vdd2      # VDD2

# ------------------------------------------------------------------
# Decoupling capacitors (100 nF) on both supply domains
# ------------------------------------------------------------------
c1 = C_0805(value="100nF")
c1[1] += vdd1
c1[2] += gnd1

c2 = C_0805(value="100nF")
c2[1] += vdd2
c2[2] += gnd2

ERC()
