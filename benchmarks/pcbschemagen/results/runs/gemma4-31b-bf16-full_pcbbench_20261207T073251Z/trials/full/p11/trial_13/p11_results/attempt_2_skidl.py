from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H")

# MOSFET Template
# Pins: 1-6: S, 7: KS, 8: G, 9-16: D
MOSFET_TOLT = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H", TEMPLATE=True)

# Instantiate MOSFETs
qh = MOSFET_TOLT()
ql = MOSFET_TOLT()

# High-Side MOSFET Connections
# Connect all Drain pins (9-16)
qh[9] += vbus_p
qh[10] += vbus_p
qh[11] += vbus_p
qh[12] += vbus_p
qh[13] += vbus_p
qh[14] += vbus_p
qh[15] += vbus_p
qh[16] += vbus_p

# Connect all Source pins (1-6)
qh[1] += vsw
qh[2] += vsw
qh[3] += vsw
qh[4] += vsw
qh[5] += vsw
qh[6] += vsw

qh[8] += gate_h  # Gate
qh[7] += ks_h    # Kelvin Source

# Low-Side MOSFET Connections
# Connect all Drain pins (9-16)
ql[9] += vsw
ql[10] += vsw
ql[11] += vsw
ql[12] += vsw
ql[13] += vsw
ql[14] += vsw
ql[15] += vsw
ql[16] += vsw

# Connect all Source pins (1-6)
ql[1] += gnd
ql[2] += gnd
ql[3] += gnd
ql[4] += gnd
ql[5] += gnd
ql[6] += gnd

ql[8] += gate_l  # Gate
ql[7] += gnd     # Kelvin Source

# High dv/dt Decoupling Loop
C_FILM = Part("test", "C_film", footprint="test:C_film", TEMPLATE=True)
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
