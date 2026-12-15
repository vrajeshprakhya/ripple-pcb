from skidl import *

# Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

# MOSFETs (high-side and low-side)
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-side MOSFET connections
q1[5,6,7,8,9] += vbus          # Drain pins to VBUS+
q1[1,2,3] += vsw               # Source pins to VSW
q1[4] += r_gh[2]               # Gate through resistor

# Low-side MOSFET connections
q2[5,6,7,8,9] += vsw           # Drain pins to VSW
q2[1,2,3] += gnd               # Source pins to GND
q2[4] += r_gl[2]               # Gate through resistor

# Gate drive connections
gate_h += r_gh[1]
gate_l += r_gl[1]

# Decoupling capacitors (8x 100nF between VBUS+ and GND)
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
