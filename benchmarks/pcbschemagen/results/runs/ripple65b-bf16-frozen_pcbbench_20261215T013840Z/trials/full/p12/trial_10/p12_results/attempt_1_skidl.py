from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 48 V input bus (high-side drain)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Half-bridge switch node (output)
pgnd   = Net("PGND")      # Power ground

# ------------------------------------------------------------------
# Gate resistors (series gate drive resistors)
# ------------------------------------------------------------------
r_gh = Part("test", "R", value="10k", footprint="test:R_0805")
r_gl = Part("test", "R", value="10k", footprint="test:R_0805")

gate_h += r_gh[1]
r_gh[2] += Net("Q1_GATE")   # placeholder, replaced below

# ------------------------------------------------------------------
# High-side MOSFET (q1): drain -> VBUS+, source -> VSW, gate -> GATE_H
# ------------------------------------------------------------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3] += vsw            # Source pins (1,2,3) -> VSW
q1[4]      += r_gh[2]         # Gate (4) -> gate resistor
q1[5, 6, 7, 8, 9] += vbus_p   # Drain pins (5,6,7,8,9) -> VBUS+

# ------------------------------------------------------------------
# Low-side MOSFET (q2): drain -> VSW, source -> PGND, gate -> GATE_L
# ------------------------------------------------------------------
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1, 2, 3] += pgnd           # Source pins (1,2,3) -> PGND
q2[4]      += r_gl[2]         # Gate (4) -> gate resistor
q2[5, 6, 7, 8, 9] += vsw      # Drain pins (5,6,7,8,9) -> VSW

# ------------------------------------------------------------------
# Gate drive input connections
# ------------------------------------------------------------------
gate_h += r_gh[1]
gate_l += r_gl[1]

# ------------------------------------------------------------------
# VBUS decoupling: >= 8 x 100 nF between VBUS+ and PGND
# ------------------------------------------------------------------
for i in range(8):
    c = Part("test", "C", value="100nF", footprint="test:C_0805")
    c[1] += vbus_p
    c[2] += pgnd

ERC()
