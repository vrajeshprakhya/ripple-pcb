from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 48 V input power rail
vsw    = Net("VSW")       # Switching node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET  (BSC052N08NS5, 80 V, TDSON-8 ~ 8x8 mm QFN)
#   Pins 1,2,3 = Source ; Pin 4 = Gate ; Pins 5,6,7,8,9 = Drain
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vbus_p   # All drain pins -> VBUS+
q1[1, 2, 3]       += vsw      # All source pins -> VSW
q1[4]             += gate_h   # Gate

# ============================================================
# Low-side MOSFET  (BSC052N08NS5)
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5, 6, 7, 8, 9] += vsw      # All drain pins -> VSW
q2[1, 2, 3]       += gnd      # All source pins -> GND
q2[4]             += gate_l   # Gate

# ============================================================
# Gate series resistors (Gate Resistor Rule)
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# VBUS decoupling: >= 8 x 100 nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
