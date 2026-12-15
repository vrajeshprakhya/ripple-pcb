from skidl import *

# Define Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
q_high = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_high[4] += gate_h             # Gate
q_high[1, 2, 3] += vsw          # Source
q_high[5, 6, 7, 8, 9] += vbus   # Drain

# Low-Side MOSFET
q_low = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_low[4] += gate_l             # Gate
q_low[1, 2, 3] += gnd           # Source
q_low[5, 6, 7, 8, 9] += vsw     # Drain

# High dv/dt decoupling loop: 8 capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
