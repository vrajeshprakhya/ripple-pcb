from skidl import *

# Define nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin source nets (separate from power source nets)
vsw_ks = Net("VSW_KS")   # High-side Kelvin source
gnd_ks = Net("GND_KS")   # Low-side Kelvin source

# High-side MOSFET (TO-247-4 SiC)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus    # Drain -> VBUS+
q1[2] += vsw     # Source -> power switch node VSW
q1[3] += vsw_ks  # Kelvin Source -> dedicated KS net
q1[4] += gate_h  # Gate -> GATE_H

# Low-side MOSFET (TO-247-4 SiC)
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw     # Drain -> VSW
q2[2] += gnd     # Source -> power ground
q2[3] += gnd_ks  # Kelvin Source -> dedicated KS net
q2[4] += gate_l  # Gate -> GATE_L

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
