from skidl import *

# Define nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
u1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
u2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side MOSFET connections
u1[1] += vbus   # Drain
u1[2] += vsw    # Source
u1[3] += vsw    # Kelvin Source
u1[4] += gate_h # Gate

# Low-side MOSFET connections
u2[1] += vsw    # Drain
u2[2] += gnd    # Source
u2[3] += gnd    # Kelvin Source
u2[4] += gate_l # Gate

# Gate resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
gate_h += r1[1]
r1[2] += u1[4]
gate_l += r2[1]
r2[2] += u2[4]

# Decoupling capacitors: 8x 100nF between VSW and GND
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

c1[1] += vsw
c1[2] += gnd
c2[1] += vsw
c2[2] += gnd
c3[1] += vsw
c3[2] += gnd
c4[1] += vsw
c4[2] += gnd
c5[1] += vsw
c5[2] += gnd
c6[1] += vsw
c6[2] += gnd
c7[1] += vsw
c7[2] += gnd
c8[1] += vsw
c8[2] += gnd

ERC()
