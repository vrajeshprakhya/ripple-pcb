from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h_net = Net("GATE_H")
gate_l_net = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
# IMW65R015M2H: 1=Gate, 2=Drain, 3=Source
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Half-Bridge Connections
qh[2] += vbus_p  # High-side Drain to VBUS+
qh[3] += vsw     # High-side Source to VSW

ql[2] += vsw     # Low-side Drain to VSW
ql[3] += gnd     # Low-side Source to GND

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h_net += rg_h[1]
rg_h[2] += qh[1]

gate_l_net += rg_l[1]
rg_l[2] += ql[1]

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
