from skidl import *

# Define Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate MOSFETs
q_high = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_low = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-Side MOSFET Connections
q_high[5] += vbus
q_high[6] += vbus
q_high[7] += vbus
q_high[8] += vbus
q_high[9] += vbus
q_high[1] += vsw
q_high[2] += vsw
q_high[3] += vsw

# High-Side Gate Resistor
rg_h = R_0805(value="4.7k")
gate_h_in += rg_h[1]
rg_h[2] += q_high[4]

# Low-Side MOSFET Connections
q_low[5] += vsw
q_low[6] += vsw
q_low[7] += vsw
q_low[8] += vsw
q_low[9] += vsw
q_low[1] += gnd
q_low[2] += gnd
q_low[3] += gnd

# Low-Side Gate Resistor
rg_l = R_0805(value="4.7k")
gate_l_in += rg_l[1]
rg_l[2] += q_low[4]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
