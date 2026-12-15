from skidl import *

# Define nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")
ks1 = Net("KS1")   # Kelvin source return for high-side
ks2 = Net("KS2")   # Kelvin source return for low-side

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
u1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
u2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side MOSFET connections
u1[1] += vbus    # Drain -> VBUS+
u1[2] += vsw     # Source -> VSW
u1[3] += ks1     # Kelvin Source -> dedicated KS1 net
u1[4] += gate_h  # Gate -> GATE_H

# Low-side MOSFET connections
u2[1] += vsw     # Drain -> VSW
u2[2] += gnd     # Source -> GND
u2[3] += ks2     # Kelvin Source -> dedicated KS2 net
u2[4] += gate_l  # Gate -> GATE_L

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

for c in (c1, c2, c3, c4, c5, c6, c7, c8):
    c[1] += vsw
    c[2] += gnd

ERC()
