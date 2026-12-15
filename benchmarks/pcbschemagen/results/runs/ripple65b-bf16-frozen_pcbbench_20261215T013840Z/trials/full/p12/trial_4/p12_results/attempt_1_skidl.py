from skidl import *

# Define nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# High-side MOSFET (Q1)
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1,2,3] += vsw               # Source pins to VSW
q1[4] += gate_h                # Gate to GATE_H (through resistor below)
q1[5,6,7,8,9] += vbus          # Drain pins to VBUS+

# Low-side MOSFET (Q2)
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1,2,3] += gnd               # Source pins to GND
q2[4] += gate_l                # Gate to GATE_L (through resistor below)
q2[5,6,7,8,9] += vsw           # Drain pins to VSW

# Gate resistors (1k ohm)
r1 = Part("test", "R", value="1k", footprint="test:R_0805")
gate_h += r1[1]
r1[2] += q1[4]

r2 = Part("test", "R", value="1k", footprint="test:R_0805")
gate_l += r2[1]
r2[2] += q2[4]

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
for i in range(8):
    c = Part("test", "C", value="100nF", footprint="test:C_0805")
    c[1] += vbus
    c[2] += gnd

ERC()
