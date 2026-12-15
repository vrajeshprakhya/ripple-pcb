from skidl import *

# Define nets
vbus = Net("VBUS+")
gnd  = Net("GND")
vsw  = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-side MOSFET (TO-247-3)
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += R_0805(value="10k")[2]   # Gate through series resistor
q1[2] += vbus                     # Drain to VBUS+
q1[3] += vsw                      # Source to VSW

# Low-side MOSFET (TO-247-3)
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += R_0805(value="10k")[2]   # Gate through series resistor
q2[2] += vsw                      # Drain to VSW
q2[3] += gnd                      # Source to GND

# Gate drive input resistors
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")
r_gh[1] += gate_h
r_gh[2] += q1[1]
r_gl[1] += gate_l
r_gl[2] += q2[1]

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
c1 = C_0805(value="100nF")
c1[1] += vbus
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vbus
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vbus
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vbus
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vbus
c5[2] += gnd

c6 = C_0805(value="100nF")
c6[1] += vbus
c6[2] += gnd

c7 = C_0805(value="100nF")
c7[1] += vbus
c7[2] += gnd

c8 = C_0805(value="100nF")
c8[1] += vbus
c8[2] += gnd

ERC()
