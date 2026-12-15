from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h   = Net("KS_H")
ks_l   = Net("KS_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-Side MOSFET Connections
rg_h = R_0805(value="10k")
gate_h += rg_h[1]
rg_h[2] += qh[1]

qh[2] += ks_h                    # Kelvin Source
qh[3,4,5,6,7,8,9] += vsw         # All Source pins to VSW
qh[10,11,12] += vbus_p           # All Drain pins to VBUS+

# Low-Side MOSFET Connections
rg_l = R_0805(value="10k")
gate_l += rg_l[1]
rg_l[2] += ql[1]

ql[2] += ks_l                    # Kelvin Source
ql[3,4,5,6,7,8,9] += gnd         # All Source pins to GND
ql[10,11,12] += vsw              # All Drain pins to VSW

# Decoupling Capacitors (8 required for high dv/dt loop)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
