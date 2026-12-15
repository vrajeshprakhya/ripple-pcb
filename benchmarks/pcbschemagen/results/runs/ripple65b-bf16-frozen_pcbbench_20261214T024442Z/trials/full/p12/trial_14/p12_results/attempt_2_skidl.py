from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48 V input rail
gnd    = Net("GND")       # Power ground
vsw    = Net("VSW")       # Switch node (half-bridge output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series with MOSFET gates)
# ============================================================
r_gh = R_0805(value="1k")   # Gate_H series resistor
r_gl = R_0805(value="1k")   # Gate_L series resistor

# ============================================================
# High-side MOSFET  (BSC052N08NS5, 80 V, TDSON-8)
#   Drain -> VBUS+,  Source -> VSW,  Gate -> GATE_H (via R)
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1,2,3]      += vsw        # Source pins (1,2,3) -> switch node
q1[5,6,7,8,9]  += vbus_p     # Drain pins (5,6,7,8) + tab (9) -> VBUS+
q1[4]          += r_gh[1]    # Gate pin -> gate resistor

# ============================================================
# Low-side MOSFET  (BSC052N08NS5, 80 V, TDSON-8)
#   Drain -> VSW,  Source -> GND,  Gate -> GATE_L (via R)
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1,2,3]      += gnd        # Source pins (1,2,3) -> GND
q2[5,6,7,8,9]  += vsw        # Drain pins (5,6,7,8) + tab (9) -> switch node
q2[4]          += r_gl[1]    # Gate pin -> gate resistor

# ============================================================
# Gate drive connections
# ============================================================
gate_h += r_gh[2]   # External GATE_H drive -> high-side gate resistor
gate_l += r_gl[2]   # External GATE_L drive -> low-side gate resistor

# ============================================================
# VBUS decoupling: 8 x 100 nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
