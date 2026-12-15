from skidl import *

# Define nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# High-side MOSFET (TO-247-3)
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
# Low-side MOSFET (TO-247-3)
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Connect high-side MOSFET
q1[2] += vbus      # Drain to VBUS+
q1[3] += vsw       # Source to VSW
q1[1] += gate_h    # Gate to GATE_H (through resistor below)

# Connect low-side MOSFET
q2[2] += vsw       # Drain to VSW
q2[3] += gnd       # Source to GND
q2[1] += gate_l    # Gate to GATE_L (through resistor below)

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

# Gate resistors (10k) for gate drive protection
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
r_gh[2] += q1[1]

gate_l += r_gl[1]
r_gl[2] += q2[1]

ERC()
