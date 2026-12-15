from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side connections
qh[2] += vbus_p    # Drain to VBUS+
qh[3] += vsw       # Source to VSW
rh = R_0805(value="10")
gate_h_in += rh[1]
rh[2] += qh[1]     # Gate resistor

# Low-side connections
ql[2] += vsw       # Drain to VSW
ql[3] += gnd       # Source to GND
rl = R_0805(value="10")
gate_l_in += rl[1]
rl[2] += ql[1]     # Gate resistor

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
