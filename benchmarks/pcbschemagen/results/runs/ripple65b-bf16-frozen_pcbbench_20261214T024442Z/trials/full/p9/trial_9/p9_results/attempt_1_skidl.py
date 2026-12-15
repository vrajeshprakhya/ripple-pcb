from skidl import *

# Define nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# High-side MOSFET (TO-247-4 SiC)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus   # Drain
q1[2] += vsw    # Source
q1[3] += vsw    # Kelvin Source
q1[4] += gate_h # Gate

# Low-side MOSFET (TO-247-4 SiC)
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw    # Drain
q2[2] += gnd    # Source
q2[3] += gnd    # Kelvin Source
q2[4] += gate_l # Gate

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
