from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# MOSFET Template
MOSFET_TOLT = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H", TEMPLATE=True)

# Instantiate MOSFETs
qh = MOSFET_TOLT()
ql = MOSFET_TOLT()

# High-Side MOSFET Connections
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Sources to VSW
qh[8] += gate_h                              # Gate to GATE_H
qh[7] += Net("KS_H")                         # Kelvin Source to separate net

# Low-Side MOSFET Connections
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                  # Sources to GND
ql[8] += gate_l                              # Gate to GATE_L
ql[7] += gnd                                 # Kelvin Source to GND (Low-side reference)

# High dv/dt Decoupling Loop
# Requirement: At least 8 decoupling caps
C_FILM = Part("test", "C_film", TEMPLATE=True, footprint="test:C_film")
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
