from skidl import *

# Nets
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd    = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs (TO-247-3: 1=G, 2=D, 3=S)
u1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
u2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Gate resistors and gate-source resistors
rg1  = R_0805(value="10")
rg2  = R_0805(value="10")
rgs1 = R_0805(value="10k")
rgs2 = R_0805(value="10k")

# High-side MOSFET connections
u1[2] += vbus          # Drain to VBUS+
u1[3] += vsw           # Source to VSW
u1[1] += rg1[1]        # Gate through series resistor
rg1[2] += gate_h       # Resistor to GATE_H
rgs1[1] += u1[1]       # Gate-source resistor from gate
rgs1[2] += u1[3]       # to source (VSW)

# Low-side MOSFET connections
u2[2] += vsw           # Drain to VSW
u2[3] += gnd           # Source to GND
u2[1] += rg2[1]        # Gate through series resistor
rg2[2] += gate_l       # Resistor to GATE_L
rgs2[1] += u2[1]       # Gate-source resistor from gate
rgs2[2] += u2[3]       # to source (GND)

# Decoupling capacitors: 8x 100nF from VBUS+ to GND
c1 = C_0805(value="100nF")
c1[1] += vbus
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vbus
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vbus
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vbus
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vbus
c5[2] += gnd

c6 = C_0805(value="100nF")
c6[1] += vbus
c6[2] += gnd

c7 = C_0805(value="100nF")
c7[1] += vbus
c7[2] += gnd

c8 = C_0805(value="100nF")
c8[1] += vbus
c8[2] += gnd

ERC()
