from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# High-side MOSFET
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus_p   # Drain pins to VBUS+
q1[1,2,3,4,5,6] += vsw                  # Source pins to VSW
q1[7] += vsw                            # Kelvin source to VSW
q1[8] += gate_h                         # Gate to GATE_H

# Low-side MOSFET
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw       # Drain pins to VSW
q2[1,2,3,4,5,6] += gnd                  # Source pins to GND
q2[7] += gnd                            # Kelvin source to GND
q2[8] += gate_l                         # Gate to GATE_L

# Decoupling capacitors on VBUS+ (at least 8 required)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
