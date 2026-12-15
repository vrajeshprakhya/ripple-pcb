from skidl import *

# Nets
vbus   = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# High-side MOSFET
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
# Drain pins to VBUS+
q1[5,6,7,8,9] += vbus
# Source pins to VSW
q1[1,2,3] += vsw
# Gate to GATE_H
q1[4] += gate_h

# Low-side MOSFET
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
# Drain pins to VSW
q2[5,6,7,8,9] += vsw
# Source pins to GND
q2[1,2,3] += gnd
# Gate to GATE_L
q2[4] += gate_l

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

for c in [c1, c2, c3, c4, c5, c6, c7, c8]:
    c[1] += vbus
    c[2] += gnd

ERC()
