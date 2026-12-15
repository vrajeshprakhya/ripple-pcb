from skidl import *

# ============================================================
# Nets
# ============================================================
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
gate  = Net("GATE")

# ============================================================
# Templates
# ============================================================
R_0805  = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805  = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_DIODE = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# ============================================================
# Q1: Pass element (reverse-polarity protection)
#     Drain -> VIN, Source -> VOUT, Gate -> divider
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vin     # Drain pins (5-9) to VIN
q1[1, 2, 3]       += vout    # Source pins (1-3) to VOUT
q1[4]             += gate    # Gate pin (4) to gate divider node

# ============================================================
# Gate voltage divider (R1: VOUT->GATE, R2: GATE->GND)
# ============================================================
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
vout += r1[1]
r1[2] += gate
gate += r2[1]
r2[2] += gnd

# ============================================================
# D1: TVS / transient clamp (anode -> VIN, cathode -> GND)
# ============================================================
d1 = D_DIODE(value="BAT165")
d1[2] += vin    # Anode
d1[1] += gnd    # Cathode

# ============================================================
# Indicator: D2 (anode -> VOUT) + R3 (cathode -> GND)
# ============================================================
r3 = R_0805(value="1k")
d2 = D_DIODE(value="BAT165")
d2[2] += vout        # Anode
d2[1] += r3[1]       # Cathode -> R3
r3[2] += gnd

# ============================================================
# Decoupling capacitors
# ============================================================
c1 = C_0805(value="100nF")
c1[1] += vout
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vin
c2[2] += gnd

ERC()
