from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# ============================================================
# Templates for passives
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series gate drive)
# ============================================================
r_hs = R_0805(value="10k")
r_ls = R_0805(value="10k")

# ============================================================
# High-side MOSFET: BSC052N08NS5 (80V, TDSON-8 / QFN-8)
#   Drain -> VBUS+, Source -> VSW, Gate -> GATE_H (via resistor)
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vbus_p      # Drain pins (incl. tab)
q1[1, 2, 3]       += vsw         # Source pins
q1[4]             += r_hs[1]     # Gate

# ============================================================
# Low-side MOSFET: BSC052N08NS5
#   Drain -> VSW, Source -> GND, Gate -> GATE_L (via resistor)
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5, 6, 7, 8, 9] += vsw         # Drain pins (incl. tab)
q2[1, 2, 3]       += gnd         # Source pins
q2[4]             += r_ls[1]     # Gate

# ============================================================
# Gate drive input connections
# ============================================================
r_hs[2] += gate_h
r_ls[2] += gate_l

# ============================================================
# VBUS decoupling: 8x 100nF from VBUS+ to GND (high dv/dt loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
