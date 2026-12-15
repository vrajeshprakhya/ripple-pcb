from skidl import *

# ----------------------------
# Net definitions
# ----------------------------
vbus   = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# Kelvin source nets (separate from power source nets)
vsw_ks = Net("VSW_KS")
gnd_ks = Net("GND_KS")

# ----------------------------
# Templates for passives
# ----------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------
# MOSFETs (TOLL package with Kelvin source)
# ----------------------------
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# ----------------------------
# Gate resistors
# ----------------------------
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")

# ----------------------------
# High-side MOSFET
# ----------------------------
# Drain pins (10,11,12) -> VBUS+
vbus += qh[10, 11, 12]

# Power source pins (3-9) -> VSW
vsw += qh[3, 4, 5, 6, 7, 8, 9]

# Kelvin source pin (2) -> dedicated VSW_KS net
vsw_ks += qh[2]

# Low-inductance join between Kelvin source and power source
# (0 ohm resistor models the package-level low-inductance tie)
r_ks_h = R_0805(value="0")
r_ks_h[1] += vsw_ks
r_ks_h[2] += vsw

# Gate (1) -> gate resistor -> GATE_H
qh[1] += r_gate_h[2]
r_gate_h[1] += gate_h

# ----------------------------
# Low-side MOSFET
# ----------------------------
# Drain pins (10,11,12) -> VSW
vsw += ql[10, 11, 12]

# Power source pins (3-9) -> GND
gnd += ql[3, 4, 5, 6, 7, 8, 9]

# Kelvin source pin (2) -> dedicated GND_KS net
gnd_ks += ql[2]

# Low-inductance join between Kelvin source and power source
r_ks_l = R_0805(value="0")
r_ks_l[1] += gnd_ks
r_ks_l[2] += gnd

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
