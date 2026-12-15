from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48V input bus (high voltage rail)
vsw    = Net("VSW")       # Switch node output
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Common ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET  (Drain -> VBUS+, Source -> VSW, Gate -> GATE_H)
# ============================================================
q_h = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_h[5, 6, 7, 8, 9] += vbus_p   # All drain pins -> VBUS+
q_h[1, 2, 3]       += vsw      # All source pins -> VSW

# ============================================================
# Low-side MOSFET  (Drain -> VSW, Source -> GND, Gate -> GATE_L)
# ============================================================
q_l = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_l[5, 6, 7, 8, 9] += vsw      # All drain pins -> VSW
q_l[1, 2, 3]       += gnd      # All source pins -> GND

# ============================================================
# Gate resistors (10 ohm series to each MOSFET gate)
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q_h[4]

gate_l += r_gl[1]
r_gl[2] += q_l[4]

# ============================================================
# VBUS decoupling: 8x 100nF from VBUS+ to GND (high dv/dt loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
