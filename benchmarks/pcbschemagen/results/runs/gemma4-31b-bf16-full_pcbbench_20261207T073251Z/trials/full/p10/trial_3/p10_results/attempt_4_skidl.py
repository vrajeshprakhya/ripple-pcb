from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
MOSFET_TOLL = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H", TEMPLATE=True)
C_FILM = Part("test", "C_film", footprint="test:C_film", TEMPLATE=True)

# High-Side MOSFET
qh = MOSFET_TOLL()
qh[1] += gate_h
qh[2] += vsw
qh[3] += vsw
qh[4] += vsw
qh[5] += vsw
qh[6] += vsw
qh[7] += vsw
qh[8] += vsw
qh[9] += vsw
qh[10] += vbus_p
qh[11] += vbus_p
qh[12] += vbus_p

# Low-Side MOSFET
ql = MOSFET_TOLL()
ql[1] += gate_l
ql[2] += gnd
ql[3] += gnd
ql[4] += gnd
ql[5] += gnd
ql[6] += gnd
ql[7] += gnd
ql[8] += gnd
ql[9] += gnd
ql[10] += vsw
ql[11] += vsw
ql[12] += vsw

# High dv/dt Decoupling Capacitors (8 units)
for i in range(8):
    c_dec = C_FILM(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
