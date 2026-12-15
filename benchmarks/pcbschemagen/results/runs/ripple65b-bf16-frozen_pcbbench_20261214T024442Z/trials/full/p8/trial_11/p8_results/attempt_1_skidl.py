from skidl import *

# Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-side MOSFET (TO-247-3)
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += gate_h  # Gate
q1[2] += vbus    # Drain
q1[3] += vsw     # Source

# Low-side MOSFET (TO-247-3)
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += gate_l  # Gate
q2[2] += vsw     # Drain
q2[3] += gnd     # Source

# Gate resistors (series with gate drive signals)
r_gh = R_0805(value="1k")
gate_h += r_gh[1]
r_gh[2] += q1[1]

r_gl = R_0805(value="1k")
gate_l += r_gl[1]
r_gl[2] += q2[1]

# Decoupling capacitors on VBUS+ (8 x 100nF for high dv/dt)
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
