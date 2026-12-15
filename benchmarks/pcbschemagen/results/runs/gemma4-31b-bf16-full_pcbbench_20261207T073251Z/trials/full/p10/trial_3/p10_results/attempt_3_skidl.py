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
qh[2] += vsw             # Kelvin Source
qh[3] += vsw             # Source 1
qh[4] += vsw             # Source 2
qh[5] += vsw             # Source 3
qh[6] += vsw             # Source 4
qh[7] += vsw             # Source 5
qh[8] += vsw             # Source 6
qh[9] += vsw             # Source 7
qh[10] += vbus_p         # Drain 1
qh[11] += vbus_p         # Drain 2
qh[12] += vbus_p         # Drain 3

# Low-Side MOSFET
ql = MOSFET_TOLL()
ql[1] += gate_l
ql[2] += gnd             # Kelvin Source
ql[3] += gnd             # Source 1
ql[4] += gnd             # Source 2
ql[5] += gnd             # Source 3
ql[6] += gnd             # Source 4
ql[7] += gnd             # Source 5
ql[8] += gnd             # Source 6
ql[9] += gnd             # Source 7
ql[10] += vsw            # Drain 1
ql[11] += vsw            # Drain 2
ql[12] += vsw            # Drain 3

# High dv/dt Decoupling Capacitors (8 units)
for i in range(8):
    cap = C_FILM(value="1uF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
