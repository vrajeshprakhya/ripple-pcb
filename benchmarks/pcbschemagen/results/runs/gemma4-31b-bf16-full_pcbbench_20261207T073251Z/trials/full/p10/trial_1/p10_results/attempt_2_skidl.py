from skidl import *

# Define Power and Signal Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Define Dedicated Kelvin Source Nets to avoid topology violation
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET (QH)
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
qh[1] += gate_h             # Gate
qh[2] += ks_h              # Kelvin Source: Dedicated net (NOT VSW)
qh[3,4,5,6,7,8,9] += vsw    # Power Source pins: VSW
qh[10,11,12] += vbus_p      # Drain pins: VBUS+

# Low-Side MOSFET (QL)
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql[1] += gate_l             # Gate
ql[2] += ks_l              # Kelvin Source: Dedicated net (NOT GND)
ql[3,4,5,6,7,8,9] += gnd    # Power Source pins: GND
ql[10,11,12] += vsw         # Drain pins: VSW

# High dv/dt Decoupling Capacitors (8 units)
# These are placed across the main power rails
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
