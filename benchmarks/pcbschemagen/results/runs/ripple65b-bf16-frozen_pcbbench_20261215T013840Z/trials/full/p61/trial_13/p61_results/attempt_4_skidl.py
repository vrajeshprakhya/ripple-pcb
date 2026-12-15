from skidl import *

# ============================================================
#  Nets
# ============================================================
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
gate = Net("GATE")

# ============================================================
#  Templates
# ============================================================
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805   = Part("test", "C", TEMPLATE, footprint="test:C_0805")
D_SOD123 = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

# ============================================================
#  Q1 - Pass MOSFET (reverse polarity protection)
#  Source -> VIN, Drain -> VOUT, Gate -> divider
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vin          # All Source pins to VIN
q1[5, 6, 7, 8, 9] += vout   # All Drain pins to VOUT
q1[4] += gate               # Gate to divider node

# ============================================================
#  Gate voltage divider (R1: VIN->GATE, R2: GATE->GND)
# ============================================================
r1 = R_0805(value="10k")
r1[1] += vin
r1[2] += gate

r2 = R_0805(value="10k")
r2[1] += gate
r2[2] += gnd

# ============================================================
#  D1 - TVS clamp (anode to GND, cathode to VIN)
# ============================================================
d1 = D_SOD123(value="TVS")
d1[1] += gnd
d1[2] += vin

# ============================================================
#  Indicator LED (VOUT -> R_LED -> LED -> GND)
# ============================================================
r_led = R_0805(value="1k")
d2 = D_SOD123(value="LED")
vout += r_led[1]
r_led[2] += d2[1]
d2[2] += gnd

# ============================================================
#  C1 - Output decoupling
# ============================================================
c1 = C_0805(value="100nF")
c1[1] += vout
c1[2] += gnd

ERC()
