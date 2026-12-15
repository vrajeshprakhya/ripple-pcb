from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
q_high = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_high[4] += gate_h             # Gate
q_high[1, 2, 3] += vsw         # Source -> Output
q_high[5, 6, 7, 8, 9] += vbus_p # Drain -> Input

# Low-Side MOSFET
q_low = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_low[4] += gate_l             # Gate
q_low[1, 2, 3] += gnd          # Source -> Ground
q_low[5, 6, 7, 8, 9] += vsw    # Drain -> Output

# High dv/dt Decoupling Capacitors (8 units)
for i in range(8):
    cap = C_0805(value="100nF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
