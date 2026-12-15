from skidl import *

# Define nets
VBUS = Net("VBUS+")
GATE_H = Net("GATE_H")
GATE_L = Net("GATE_L")
VSW = Net("VSW")
GND = Net("GND")

# MOSFET template
Q_IMZA65R015M2H = Part("test", "IMZA65R015M2H", TEMPLATE, footprint="test:IMZA65R015M2H")

# High-side MOSFET
q1 = Q_IMZA65R015M2H()
q1[1] += VBUS   # Drain
q1[2] += VSW    # Source
q1[3] += VSW    # Kelvin Source
q1[4] += GATE_H # Gate

# Low-side MOSFET
q2 = Q_IMZA65R015M2H()
q2[1] += VSW    # Drain
q2[2] += GND    # Source
q2[3] += GND    # Kelvin Source
q2[4] += GATE_L # Gate

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 4 capacitors across VBUS+ to GND
for i in range(1, 5):
    c = C_0805(value="100nF")
    c[1] += VBUS
    c[2] += GND

# 4 capacitors across VSW to GND
for i in range(5, 9):
    c = C_0805(value="100nF")
    c[1] += VSW
    c[2] += GND

ERC()
