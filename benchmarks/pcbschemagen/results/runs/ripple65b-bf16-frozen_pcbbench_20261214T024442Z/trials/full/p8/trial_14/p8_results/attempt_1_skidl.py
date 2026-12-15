from skidl import *

# Define nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# Template for capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# Connect high-side MOSFET
q1[1] += gate_h   # Gate
q1[2] += vbus     # Drain
q1[3] += vsw      # Source

# Connect low-side MOSFET
q2[1] += gate_l   # Gate
q2[2] += vsw      # Drain
q2[3] += gnd      # Source

# Decoupling capacitors: 4 between VBUS+ and GND
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

# Decoupling capacitors: 4 between VSW and GND
for i in range(4):
    c = C_0805(value="100nF")
    c[1] += vsw
    c[2] += gnd

ERC()
