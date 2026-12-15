from skidl import *

# Define nets
vin    = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")
gnd    = Net("GND")

# High-side MOSFET (TO-247-3)
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[2] += vin      # Drain to VBUS+
q1[3] += vsw      # Source to VSW
q1[1] += gate_h   # Gate to GATE_H

# Low-side MOSFET (TO-247-3)
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[2] += vsw      # Drain to VSW
q2[3] += gnd      # Source to GND
q2[1] += gate_l   # Gate to GATE_L

# Decoupling capacitors: 8x 100nF between VBUS+ and GND
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vin
    c[2] += gnd

ERC()
