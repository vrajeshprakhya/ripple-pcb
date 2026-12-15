from skidl import *

# Define nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
qh = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
ql = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-Side MOSFET Connections
qh[5, 6, 7, 8, 9] += vbus    # Drains to VBUS+
qh[1, 2, 3] += vsw           # Sources to VSW
rg_h = R_0805(value="4.7k")
gate_h += rg_h[1]
rg_h[2] += qh[4]              # Gate resistor to Gate

# Low-Side MOSFET Connections
ql[5, 6, 7, 8, 9] += vsw      # Drains to VSW
ql[1, 2, 3] += gnd            # Sources to GND
rg_l = R_0805(value="4.7k")
gate_l += rg_l[1]
rg_l[2] += ql[4]              # Gate resistor to Gate

# High dv/dt loop decoupling (8 capacitors)
for i in range(8):
    c = C_0805(value="1uF")
    c[1] += vbus
    c[2] += gnd

ERC()
