from skidl import *

# Nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# MOSFETs
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-side MOSFET
q1[1,2,3] += vsw
q1[4] += gate_h
q1[5,6,7,8,9] += vbus

# Low-side MOSFET
q2[1,2,3] += gnd
q2[4] += gate_l
q2[5,6,7,8,9] += vsw

# Decoupling capacitors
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
