from skidl import *

# Define Power and Signal Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Define Dedicated Kelvin Source Nets to avoid topology violations
vsw_ks = Net("VSW_KS")
gnd_ks = Net("GND_KS")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-Side MOSFET Connections
# Drain pins (10, 11, 12) to VBUS+
qh[10, 11, 12] += vbus_p
# Power Source pins (3-9) to VSW
qh[3, 4, 5, 6, 7, 8, 9] += vsw
# Kelvin Source (2) to dedicated Kelvin net (NOT VSW)
qh[2] += vsw_ks

# Low-Side MOSFET Connections
# Drain pins (10, 11, 12) to VSW
ql[10, 11, 12] += vsw
# Power Source pins (3-9) to GND
ql[3, 4, 5, 6, 7, 8, 9] += gnd
# Kelvin Source (2) to dedicated Kelvin net (NOT GND)
ql[2] += gnd_ks

# Gate Drive Path with damping resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h_in += rg_h[1]
rg_h[2] += qh[1]

gate_l_in += rg_l[1]
rg_l[2] += ql[1]

# High dv/dt Decoupling: 8 Film Capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
