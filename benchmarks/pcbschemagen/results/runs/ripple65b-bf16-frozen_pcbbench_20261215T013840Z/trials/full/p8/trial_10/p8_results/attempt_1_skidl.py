from skidl import *

# Define nets
VBUS   = Net("VBUS+")
GATE_H = Net("GATE_H")
GATE_L = Net("GATE_L")
VSW    = Net("VSW")
GND    = Net("GND")

# High-side MOSFET: drain to VBUS+, source to VSW, gate to GATE_H
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += GATE_H
q1[2] += VBUS
q1[3] += VSW

# Low-side MOSFET: drain to VSW, source to GND, gate to GATE_L
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += GATE_L
q2[2] += VSW
q2[3] += GND

# Decoupling capacitors for high dv/dt loop (8x 100nF across VBUS+ and GND)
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
    c[1] += VBUS
    c[2] += GND

ERC()
