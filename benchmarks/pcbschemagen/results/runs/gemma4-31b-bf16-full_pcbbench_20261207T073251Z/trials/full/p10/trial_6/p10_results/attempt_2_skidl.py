from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin Source nets to prevent topology violation
ks_h   = Net("KS_H")
ks_l   = Net("KS_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-Side MOSFET Connections
qh[10, 11, 12] += vbus_p        # Drain to VBUS+
qh[3, 4, 5, 6, 7, 8, 9] += vsw  # Power Source to VSW
qh[2] += ks_h                   # Kelvin Source to dedicated return net (NOT VSW)

# Low-Side MOSFET Connections
ql[10, 11, 12] += vsw           # Drain to VSW
ql[3, 4, 5, 6, 7, 8, 9] += gnd   # Power Source to GND
ql[2] += ks_l                   # Kelvin Source to dedicated return net (NOT GND)

# Gate Drive Path
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h += rg_h[1]
rg_h[2] += qh[1]

gate_l += rg_l[1]
rg_l[2] += ql[1]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
