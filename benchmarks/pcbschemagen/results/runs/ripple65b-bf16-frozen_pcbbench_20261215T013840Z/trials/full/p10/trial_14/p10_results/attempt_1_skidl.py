from skidl import *

# ----------------------------
# Net definitions
# ----------------------------
vbus   = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# ----------------------------
# Templates for passives
# ----------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------
# MOSFETs (TOLL package, Kelvin source)
# ----------------------------
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# ----------------------------
# Gate resistors
# ----------------------------
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")

# ----------------------------
# High-side MOSFET connections
# ----------------------------
# Drain pins (10,11,12) -> VBUS+
vbus += qh[10, 11, 12]

# Source pins (3-9) and Kelvin source (2) -> VSW
vsw += qh[2, 3, 4, 5, 6, 7, 8, 9]

# Gate (1) -> gate resistor -> GATE_H
qh[1] += r_gate_h[2]
r_gate_h[1] += gate_h

# ----------------------------
# Low-side MOSFET connections
# ----------------------------
# Drain pins (10,11,12) -> VSW
vsw += ql[10, 11, 12]

# Source pins (3-9) and Kelvin source (2) -> GND
gnd += ql[2, 3, 4, 5, 6, 7, 8, 9]

# Gate (1) -> gate resistor -> GATE_L
ql[1] += r_gate_l[2]
r_gate_l[1] += gate_l

# ----------------------------
# Decoupling capacitors (8 x 100nF on VBUS+ to GND)
# ----------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

# ----------------------------
# ERC check
# ----------------------------
ERC()
