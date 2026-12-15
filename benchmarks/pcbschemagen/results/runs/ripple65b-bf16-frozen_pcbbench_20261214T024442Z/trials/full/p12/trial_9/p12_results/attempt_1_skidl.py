from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48 V input bus (high-side drain)
vsw    = Net("VSW")       # Switch node (half-bridge output)
gnd    = Net("GND")       # Power ground (low-side source)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Integrated Half-Bridge Power Stage (LMG3410R050 x2)
#   High-side: Drain -> VBUS+, Source -> VSW,  Gate <- GATE_H
#   Low-side : Drain -> VSW,   Source -> GND,  Gate <- GATE_L
# ============================================================
q1 = Part("test", "LMG3410R050", footprint="test:LMG3410R050")
q1[5]      += vbus_p      # Drain to VBUS+
q1[1,2,3]  += vsw         # All Source pins to VSW
q1[4]      += gate_h      # Gate input

q2 = Part("test", "LMG3410R050", footprint="test:LMG3410R050")
q2[5]      += vsw         # Drain to VSW
q2[1,2,3]  += gnd         # All Source pins to GND
q2[4]      += gate_l      # Gate input

# ============================================================
# Gate series resistors (Gate Resistor Rule)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# VBUS decoupling: 8x 100nF from VBUS+ to GND (high dv/dt loop)
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
