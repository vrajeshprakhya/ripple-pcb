from skidl import *

# Define Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
# MOSFET footprint matches part name as per instructions
MOSFET_PART = Part("test", "BSC052N08NS5", TEMPLATE, footprint="test:BSC052N08NS5")

# Instantiate MOSFETs
qh = MOSFET_PART()
ql = MOSFET_PART()

# High-Side MOSFET Connections
# Drain pins: 5, 6, 7, 8, 9
qh[5] += vbus
qh[6] += vbus
qh[7] += vbus
qh[8] += vbus
qh[9] += vbus
# Source pins: 1, 2, 3
qh[1] += vsw
qh[2] += vsw
qh[3] += vsw
# Gate pin: 4
rh = R_0805(value="1k")
gate_h += rh[1]
rh[2] += qh[4]

# Low-Side MOSFET Connections
# Drain pins: 5, 6, 7, 8, 9
ql[5] += vsw
ql[6] += vsw
ql[7] += vsw
ql[8] += vsw
ql[9] += vsw
# Source pins: 1, 2, 3
ql[1] += gnd
ql[2] += gnd
ql[3] += gnd
# Gate pin: 4
rl = R_0805(value="1k")
gate_l += rl[1]
rl[2] += ql[4]

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
