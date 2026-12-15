from skidl import *

# Define nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
MOSFET = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-Side MOSFET
q_high = MOSFET()
q_high[5, 6, 7, 8, 9] += vbus_p  # Drains to VBUS+
q_high[1, 2, 3] += vsw           # Sources to VSW
# Gate connection with resistor
rh = R_0805(value="4.7k")
gate_h += rh[1]
rh[2] += q_high[4]

# Low-Side MOSFET
q_low = MOSFET()
q_low[5, 6, 7, 8, 9] += vsw       # Drains to VSW
q_low[1, 2, 3] += gnd            # Sources to GND
# Gate connection with resistor
rl = R_0805(value="4.7k")
gate_l += rl[1]
rl[2] += q_low[4]

# High dv/dt decoupling capacitors (8 required)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
