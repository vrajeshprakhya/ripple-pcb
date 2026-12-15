from skidl import *

# Define nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# High-side MOSFET
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5,6,7,8,9] += vbus   # Drain pins
q1[1,2,3] += vsw        # Source pins
q1[4] += gate_h         # Gate

# Low-side MOSFET
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5,6,7,8,9] += vsw    # Drain pins
q2[1,2,3] += gnd        # Source pins
q2[4] += gate_l         # Gate

# Decoupling capacitors (8 total, 100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

# Bus decoupling: VBUS+ to GND
c1[1] += vbus; c1[2] += gnd
c2[1] += vbus; c2[2] += gnd
c3[1] += vbus; c3[2] += gnd
c4[1] += vbus; c4[2] += gnd

# Switching node decoupling: VSW to GND
c5[1] += vsw; c5[2] += gnd
c6[1] += vsw; c6[2] += gnd
c7[1] += vsw; c7[2] += gnd
c8[1] += vsw; c8[2] += gnd

ERC()
