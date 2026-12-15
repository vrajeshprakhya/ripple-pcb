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
# MOSFET Footprint must match part name as per instructions
MOSFET_PART = Part("test", "BSC052N08NS5", TEMPLATE, footprint="test:BSC052N08NS5")

# Instantiate MOSFETs
q_high = MOSFET_PART()
q_low = MOSFET_PART()

# High-Side MOSFET Connections
# Pins: 1,2,3=Source | 4=Gate | 5,6,7,8,9=Drain
q_high[5] += vbus_p
q_high[6] += vbus_p
q_high[7] += vbus_p
q_high[8] += vbus_p
q_high[9] += vbus_p

q_high[1] += vsw
q_high[2] += vsw
q_high[3] += vsw

rh = R_0805(value="4.7k")
gate_h += rh[1]
rh[2] += q_high[4]

# Low-Side MOSFET Connections
# Pins: 1,2,3=Source | 4=Gate | 5,6,7,8,9=Drain
q_low[5] += vsw
q_low[6] += vsw
q_low[7] += vsw
q_low[8] += vsw
q_low[9] += vsw

q_low[1] += gnd
q_low[2] += gnd
q_low[3] += gnd

rl = R_0805(value="4.7k")
gate_l += rl[1]
rl[2] += q_low[4]

# High dv/dt decoupling capacitors (8 required)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
