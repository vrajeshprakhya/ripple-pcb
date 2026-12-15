from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48 V input bus
vsw    = Net("VSW")       # Switch node (half-bridge output)
gnd    = Net("GND")       # Power / logic ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# High-side MOSFET  Q1  (BSC052N08NS5, 80 V, TDSON-8 / QFN-8)
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3]      += vsw        # Source pins -> VSW
q1[4]            += gate_h     # Gate
q1[5, 6, 7, 8, 9] += vbus_p   # Drain pins (incl. tab) -> VBUS+

# ============================================================
# Low-side MOSFET  Q2  (BSC052N08NS5, 80 V, TDSON-8 / QFN-8)
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1, 2, 3]      += gnd        # Source pins -> GND
q2[4]            += gate_l     # Gate
q2[5, 6, 7, 8, 9] += vsw       # Drain pins (incl. tab) -> VSW

# ============================================================
# Gate drive resistors (series, 10 ohm)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# Gate pull-down resistors (10 kohm gate -> source)
# ============================================================
r_pd1 = R_0805(value="10k")
r_pd2 = R_0805(value="10k")

q1[4] += r_pd1[1]
r_pd1[2] += vsw          # HS gate pull-down to its source (VSW)

q2[4] += r_pd2[1]
r_pd2[2] += gnd          # LS gate pull-down to its source (GND)

# ============================================================
# VBUS+ high-dv/dt decoupling: 8 x 100 nF
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
