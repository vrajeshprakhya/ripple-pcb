from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Instantiate Templates as per System Prompt
# MOSFET Template
MOSFET_TOLL = Part("test", "IMT65R033M2H", TEMPLATE, footprint="test:IMT65R033M2H")
# Capacitor Template
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = MOSFET_TOLL()
qh[1] += gate_h
qh[2] += vsw            # Kelvin Source
qh[3,4,5,6,7,8,9] += vsw # Power Source pins
qh[10,11,12] += vbus_p   # Drain pins

# Low-Side MOSFET
ql = MOSFET_TOLL()
ql[1] += gate_l
ql[2] += gnd            # Kelvin Source
ql[3,4,5,6,7,8,9] += gnd # Power Source pins
ql[10,11,12] += vsw      # Drain pins

# High dv/dt Decoupling Capacitors (8 units)
# Connected between VBUS+ and GND
for i in range(8):
    c_dec = C_FILM(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
