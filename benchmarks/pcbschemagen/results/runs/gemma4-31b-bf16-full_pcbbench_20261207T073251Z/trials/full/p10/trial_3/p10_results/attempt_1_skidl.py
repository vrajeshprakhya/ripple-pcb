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
R_0805 = Part("test", "R", footprint="test:R_0805", TEMPLATE=True)

# High-Side MOSFET
qh = MOSFET_TOLL()
qh[1] += gate_h
qh[2] += vsw            # Kelvin Source for HS connects to the floating source node
qh[3,4,5,6,7,8,9] += vsw # Power Source pins
qh[10,11,12] += vbus_p   # Drain pins

# Low-Side MOSFET
ql = MOSFET_TOLL()
ql[1] += gate_l
ql[2] += gnd            # Kelvin Source for LS connects to GND
ql[3,4,5,6,7,8,9] += gnd # Power Source pins
ql[10,11,12] += vsw      # Drain pins

# High dv/dt Decoupling Capacitors (8 units)
# These are placed across the DC link (VBUS+ to GND)
for i in range(8):
    cap = C_FILM(value="1uF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
