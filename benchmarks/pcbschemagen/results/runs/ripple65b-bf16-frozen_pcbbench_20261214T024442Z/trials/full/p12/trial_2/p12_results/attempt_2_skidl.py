from skidl import *

# ---------------- Nets ----------------
vbus   = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- High-side MOSFET (Q1) ----------------
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
# Drain pins (5,6,7,8,9) -> VBUS+
q1[5, 6, 7, 8, 9] += vbus
# Source pins (1,2,3) -> VSW
q1[1, 2, 3] += vsw
# Gate pin 4 -> series gate resistor -> GATE_H
q1[4] += r_gh[2]

# ---------------- Low-side MOSFET (Q2) ----------------
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
# Drain pins (5,6,7,8,9) -> VSW
q2[5, 6, 7, 8, 9] += vsw
# Source pins (1,2,3) -> GND
q2[1, 2, 3] += gnd
# Gate pin 4 -> series gate resistor -> GATE_L
q2[4] += r_gl[2]

# ---------------- Gate resistors ----------------
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")
gate_h += r_gh[1]
gate_l += r_gl[1]

# ---------------- VBUS decoupling (>= 8 caps for high dv/dt) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
