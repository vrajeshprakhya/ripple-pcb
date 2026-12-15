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
MOSFET = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-Side MOSFET
q_high = MOSFET()
q_high[5, 6, 7, 8, 9] += vbus    # Drains to VBUS+
q_high[1, 2, 3] += vsw           # Sources to VSW
# Gate path with damping resistor
rg_h = R_0805(value="4.7k")
gate_h_in += rg_h[1]
rg_h[2] += q_high[4]

# Low-Side MOSFET
q_low = MOSFET()
q_low[5, 6, 7, 8, 9] += vsw      # Drains to VSW
q_low[1, 2, 3] += gnd            # Sources to GND
# Gate path with damping resistor
rg_l = R_0805(value="4.7k")
gate_l_in += rg_l[1]
rg_l[2] += q_low[4]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    cap = C_0805(value="100nF")
    cap[1] += vbus
    cap[2] += gnd

ERC()
