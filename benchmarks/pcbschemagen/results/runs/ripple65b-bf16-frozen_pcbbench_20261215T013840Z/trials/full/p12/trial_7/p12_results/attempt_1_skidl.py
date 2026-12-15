from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48 V input bus
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node output
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series gate resistors per Gate Resistor Rule)
# ============================================================
rg_h = R_0805(value="10k")   # GATE_H -> Q1 gate
rg_l = R_0805(value="10k")   # GATE_L -> Q2 gate

# ============================================================
# VBUS decoupling: 8 x 100 nF from VBUS+ to GND (high dv/dt loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

# ============================================================
# High-side MOSFET Q1 (BSC052N08NS5)
#   Drain (5,6,7,8,9) -> VBUS+
#   Source (1,2,3)    -> VSW
#   Gate (4)          -> rg_h -> GATE_H
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vsw            # Source pins -> VSW
q1[4]       += rg_h[2]        # Gate -> gate resistor
q1[5, 6, 7, 8, 9] += vbus_p   # Drain pins -> VBUS+

# ============================================================
# Low-side MOSFET Q2 (BSC052N08NS5)
#   Drain (5,6,7,8,9) -> VSW
#   Source (1,2,3)    -> GND
#   Gate (4)          -> rg_l -> GATE_L
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1, 2, 3] += gnd            # Source pins -> GND
q2[4]       += rg_l[2]        # Gate -> gate resistor
q2[5, 6, 7, 8, 9] += vsw      # Drain pins -> VSW

# ============================================================
# Gate drive signal connections
# ============================================================
gate_h += rg_h[1]
gate_l += rg_l[1]

ERC()
