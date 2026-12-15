from skidl import *

# Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-side MOSFET
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5,6,7,8,9] += vbus_p  # Drain pins
q1[1,2,3] += vsw          # Source pins
# Gate resistor
r1 = R_0805(value="1k")
q1[4] += r1[2]
r1[1] += gate_h
# Gate pull-down
r3 = R_0805(value="10k")
q1[4] += r3[1]
r3[2] += vsw

# Low-side MOSFET
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5,6,7,8,9] += vbus_p
q2[1,2,3] += gnd
# Gate resistor
r2 = R_0805(value="1k")
q2[4] += r2[2]
r2[1] += gate_l
# Gate pull-down
r4 = R_0805(value="10k")
q2[4] += r4[1]
r4[2] += gnd

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

# Additional decoupling on VSW to GND
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vsw
    c[2] += gnd

ERC()
