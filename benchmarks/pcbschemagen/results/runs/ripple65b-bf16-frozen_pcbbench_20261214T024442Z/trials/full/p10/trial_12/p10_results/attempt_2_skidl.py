from skidl import *

# Define nets
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin Source nets (separate from power source pins)
ks1 = Net("KS1")
ks2 = Net("KS2")

# High-side MOSFET (TOLL 650V SiC)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins (9-16) to VBUS+
q1[9,10,11,12,13,14,15,16] += vbus
# Power Source pins (1-6) to VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin Source (7) to dedicated KS1 net
q1[7] += ks1
# Gate (8) to GATE_H
q1[8] += gate_h

# Low-side MOSFET (TOLL 650V SiC)
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins (9-16) to VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Power Source pins (1-6) to GND
q2[1,2,3,4,5,6] += gnd
# Kelvin Source (7) to dedicated KS2 net
q2[7] += ks2
# Gate (8) to GATE_L
q2[8] += gate_l

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
