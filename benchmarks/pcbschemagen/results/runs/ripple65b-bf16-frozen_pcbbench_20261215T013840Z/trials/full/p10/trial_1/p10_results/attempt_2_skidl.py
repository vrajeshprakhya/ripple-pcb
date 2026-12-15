from skidl import *

# Define nets
vbus  = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw   = Net("VSW")
gnd   = Net("GND")

# Dedicated Kelvin Source nets (separate from power Source nets)
ks_h = Net("KS_H")   # High-side Kelvin source reference
ks_l = Net("KS_L")   # Low-side Kelvin source reference

# High-side MOSFET (IMLT65R015M2H) - TOLL 650V SiC
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus
# Power Source pins 1-6 -> VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin Source pin 7 -> dedicated KS_H net (NOT tied to power source)
q1[7] += ks_h
# Gate pin 8 -> GATE_H
q1[8] += gate_h

# Low-side MOSFET (IMT65R033M2H) - TOLL 650V SiC
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
# Drain pins 10-12 -> VSW
q2[10,11,12] += vsw
# Power Source pins 3-9 -> GND
q2[3,4,5,6,7,8,9] += gnd
# Kelvin Source pin 2 -> dedicated KS_L net (NOT tied to power source)
q2[2] += ks_l
# Gate pin 1 -> GATE_L
q2[1] += gate_l

# Decoupling capacitors: 8 x 100nF from VBUS+ to GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
