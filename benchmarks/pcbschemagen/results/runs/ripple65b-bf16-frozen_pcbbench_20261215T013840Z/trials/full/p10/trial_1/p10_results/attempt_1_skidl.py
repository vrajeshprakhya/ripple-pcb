from skidl import *

# Define nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# High-side MOSFET (IMLT65R015M2H)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 to VBUS+
q1[9,10,11,12,13,14,15,16] += vbus
# Source pins 1-6 to VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin 7 to VSW
q1[7] += vsw
# Gate pin 8 to GATE_H
q1[8] += gate_h

# Low-side MOSFET (IMT65R033M2H)
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
# Drain pins 10-12 to VSW
q2[10,11,12] += vsw
# Source pins 3-9 to GND
q2[3,4,5,6,7,8,9] += gnd
# Kelvin source pin 2 to GND
q2[2] += gnd
# Gate pin 1 to GATE_L
q2[1] += gate_l

# Decoupling capacitors: 8 x 100nF from VBUS+ to GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
