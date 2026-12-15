from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-Side Connections
qh[2] += vbus_p    # Drain to VBUS+
qh[3] += vsw       # Source to VSW
rg_h = R_0805(value="10")
gate_h_in += rg_h[1]
rg_h[2] += qh[1]    # Gate resistor to Gate

# Low-Side Connections
ql[2] += vsw       # Drain to VSW
ql[3] += gnd       # Source to GND
rg_l = R_0805(value="10")
gate_l_in += rg_l[1]
rg_l[2] += ql[1]    # Gate resistor to Gate

# High dv/dt Decoupling Loop (8 capacitors total)
# 4x Bulk Film Capacitors
for i in range(4):
    cf = C_film(value="1uF")
    cf[1] += vbus_p
    cf[2] += gnd

# 4x High-frequency Ceramic Capacitors
for i in range(4):
    cc = C_0805(value="100nF")
    cc[1] += vbus_p
    cc[2] += gnd

ERC()
