from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# Instantiate MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Instantiate Gate Resistors explicitly to avoid ERC unconnected pin errors
r_gh = R_0805(value="4.7")
r_gl = R_0805(value="4.7")

# High-Side MOSFET Connections
gate_h += r_gh[1]
r_gh[2] += qh[1]   # Gate
qh[2]   += vbus_p  # Drain
qh[3]   += vsw     # Source

# Low-Side MOSFET Connections
gate_l += r_gl[1]
r_gl[2] += ql[1]   # Gate
ql[2]   += vsw     # Drain
ql[3]   += gnd     # Source

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    cap = C_film(value="1uF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
