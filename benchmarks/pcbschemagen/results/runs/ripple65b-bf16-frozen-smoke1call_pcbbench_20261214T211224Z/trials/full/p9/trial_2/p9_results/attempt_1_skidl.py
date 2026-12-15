from skidl import *

# Nets
VBUS = Net("VBUS+")
GATE_H = Net("GATE_H")
GATE_L = Net("GATE_L")
VSW = Net("VSW")
GND = Net("GND")

# MOSFETs
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # High-side
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # Low-side

# High-side connections
q1[1] += VBUS   # Drain to VBUS+
q1[2] += VSW    # Source to VSW
q1[3] += NC     # Kelvin Source unused (no gate driver)
q1[4] += GATE_H # Gate to GATE_H

# Low-side connections
q2[1] += VSW    # Drain to VSW
q2[2] += GND    # Source to GND
q2[3] += NC     # Kelvin Source unused
q2[4] += GATE_L # Gate to GATE_L

# Decoupling capacitors (8x 100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 4 caps across VBUS+ to GND
c1 = C_0805(value="100nF")
c1[1] += VBUS
c1[2] += GND

c2 = C_0805(value="100nF")
c2[1] += VBUS
c2[2] += GND

c3 = C_0805(value="100nF")
c3[1] += VBUS
c3[2] += GND

c4 = C_0805(value="100nF")
c4[1] += VBUS
c4[2] += GND

# 4 caps across VSW to GND
c5 = C_0805(value="100nF")
c5[1] += VSW
c5[2] += GND

c6 = C_0805(value="100nF")
c6[1] += VSW
c6[2] += GND

c7 = C_0805(value="100nF")
c7[1] += VSW
c7[2] += GND

c8 = C_0805(value="100nF")
c8[1] += VSW
c8[2] += GND

ERC()
