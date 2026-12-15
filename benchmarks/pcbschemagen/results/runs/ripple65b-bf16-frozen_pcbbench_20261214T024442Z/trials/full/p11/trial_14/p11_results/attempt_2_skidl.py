from skidl import *

# Define nets
vbus   = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET connections
q1[9,10,11,12,13,14,15,16] += vbus   # Drain pins to VBUS+
q1[1,2,3,4,5,6,7] += vsw             # Source pins and Kelvin Source to VSW
q1[8] += gate_h                      # Gate to GATE_H

# Low-side MOSFET connections
q2[9,10,11,12,13,14,15,16] += vsw    # Drain pins to VSW
q2[1,2,3,4,5,6,7] += gnd             # Source pins and Kelvin Source to GND
q2[8] += gate_l                      # Gate to GATE_L

# Gate pull-down resistors (10k) - gate to source node
r1 = R_0805(value="10k")
r1[1] += gate_h
r1[2] += vsw

r2 = R_0805(value="10k")
r2[1] += gate_l
r2[2] += gnd

# 8x Decoupling capacitors (100nF) across VBUS+ and GND for high dv/dt loop
c1 = C_0805(value="100nF"); c1[1] += vbus; c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += vbus; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += vbus; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += vbus; c4[2] += gnd
c5 = C_0805(value="100nF"); c5[1] += vbus; c5[2] += gnd
c6 = C_0805(value="100nF"); c6[1] += vbus; c6[2] += gnd
c7 = C_0805(value="100nF"); c7[1] += vbus; c7[2] += gnd
c8 = C_0805(value="100nF"); c8[1] += vbus; c8[2] += gnd

ERC()
