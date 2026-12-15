from skidl import *

# Define Nets
vbus = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h_net = Net("GATE_H")
gate_l_net = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
q_high = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_high[5, 6, 7, 8, 9] += vbus    # Drains to VBUS+
q_high[1, 2, 3] += vsw           # Sources to VSW
# Gate connection via resistor
rg_h = R_0805(value="4.7k")
gate_h_net += rg_h[1]
rg_h[2] += q_high[4]

# Low-Side MOSFET
q_low = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_low[5, 6, 7, 8, 9] += vsw      # Drains to VSW
q_low[1, 2, 3] += gnd            # Sources to GND
# Gate connection via resistor
rg_l = R_0805(value="4.7k")
gate_l_net += rg_l[1]
rg_l[2] += q_low[4]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
