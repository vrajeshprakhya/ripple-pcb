from skidl import *

# ------------------------------------------------------------
# Nets
# ------------------------------------------------------------
vbus   = Net("VBUS+")     # 48 V input bus
vsw    = Net("VSW")       # Switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ------------------------------------------------------------
# Templates
# ------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------
# High-side MOSFET (Q1)
#   Drain -> VBUS+, Source -> VSW, Gate <- GATE_H via R1
# ------------------------------------------------------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5,6,7,8,9] += vbus     # Drain pins
q1[1,2,3]     += vsw      # Source pins
r1 = R_0805(value="1k")
gate_h += r1[1]
r1[2]  += q1[4]           # Gate resistor

# ------------------------------------------------------------
# Low-side MOSFET (Q2)
#   Drain -> VSW, Source -> GND, Gate <- GATE_L via R2
# ------------------------------------------------------------
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5,6,7,8,9] += vsw      # Drain pins
q2[1,2,3]     += gnd      # Source pins
r2 = R_0805(value="1k")
gate_l += r2[1]
r2[2]  += q2[4]           # Gate resistor

# ------------------------------------------------------------
# VBUS decoupling: 8 x 100 nF from VBUS+ to GND
# ------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
