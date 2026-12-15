from skidl import *

# Nets
vbus   = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# MOSFETs (TO-247-3, 650V 15mohm SiC MOSFET)
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side MOSFET: drain to VBUS+, source to VSW, gate to GATE_H
q1[2] += vbus
q1[3] += vsw
q1[1] += gate_h

# Low-side MOSFET: drain to VSW, source to GND, gate to GATE_L
q2[2] += vsw
q2[3] += gnd
q2[1] += gate_l

# Gate-source resistors (10k) to keep MOSFETs off when gate floating
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

r1[1] += q1[1]
r1[2] += q1[3]

r2[1] += q2[1]
r2[2] += q2[3]

# Decoupling capacitors: 8 x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
caps = []
for i in range(8):
    c = C_0805(value="100nF")
    caps.append(c)
    c[1] += vbus
    c[2] += gnd

ERC()
