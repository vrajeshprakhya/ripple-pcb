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
MOSFET = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-Side MOSFET
qh = MOSFET()
qh[5, 6, 7, 8, 9] += vbus    # Drains to VBUS+
qh[1, 2, 3] += vsw           # Sources to VSW
rh = R_0805(value="1k")
gate_h += rh[1]
rh[2] += qh[4]                # Gate

# Low-Side MOSFET
ql = MOSFET()
ql[5, 6, 7, 8, 9] += vsw     # Drains to VSW
ql[1, 2, 3] += gnd           # Sources to GND
rl = R_0805(value="1k")
gate_l += rl[1]
rl[2] += ql[4]                # Gate

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
