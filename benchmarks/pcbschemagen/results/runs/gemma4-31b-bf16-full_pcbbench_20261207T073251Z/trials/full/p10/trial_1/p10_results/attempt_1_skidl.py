from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
qh[1] += gate_h             # Gate
qh[2] += vsw               # Kelvin Source (connected to local source reference)
qh[3,4,5,6,7,8,9] += vsw    # Power Source pins
qh[10,11,12] += vbus_p      # Drain pins

# Low-Side MOSFET
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql[1] += gate_l             # Gate
ql[2] += gnd               # Kelvin Source (connected to local source reference)
ql[3,4,5,6,7,8,9] += gnd    # Power Source pins
ql[10,11,12] += vsw         # Drain pins

# High dv/dt Decoupling Capacitors (8 units)
# Connected across VBUS+ and GND to stabilize the DC link
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
