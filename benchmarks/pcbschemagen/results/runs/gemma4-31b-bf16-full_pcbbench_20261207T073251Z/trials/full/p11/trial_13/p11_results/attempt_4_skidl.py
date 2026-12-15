from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# Define Templates
MOSFET_TOLT = Part("test", "IMLT65R015M2H", TEMPLATE, footprint="test:IMLT65R015M2H")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# Instantiate MOSFETs
qh = MOSFET_TOLT()
ql = MOSFET_TOLT()

# High-Side MOSFET Connections
# Drain pins 9-16 to VBUS+
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p
# Source pins 1-6 to VSW
qh[1, 2, 3, 4, 5, 6] += vsw
# Gate pin 8 to GATE_H
qh[8] += gate_h
# Kelvin Source pin 7 to dedicated KS_H net
qh[7] += ks_h

# Low-Side MOSFET Connections
# Drain pins 9-16 to VSW
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw
# Source pins 1-6 to GND
ql[1, 2, 3, 4, 5, 6] += gnd
# Gate pin 8 to GATE_L
ql[8] += gate_l
# Kelvin Source pin 7 to dedicated KS_L net (Avoids Kelvin Violation)
ql[7] += ks_l

# High dv/dt Decoupling Loop (8 capacitors)
# These are connected across the power rails (VBUS+ to GND)
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
