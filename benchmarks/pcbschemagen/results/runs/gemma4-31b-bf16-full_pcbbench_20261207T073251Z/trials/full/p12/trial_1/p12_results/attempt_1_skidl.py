from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate MOSFETs
# High-Side MOSFET
q_high = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_high[5, 6, 7, 8, 9] += vbus_p  # Drains to VBUS+
q_high[4] += gate_h              # Gate to GATE_H
q_high[1, 2, 3] += vsw           # Sources to VSW

# Low-Side MOSFET
q_low = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_low[5, 6, 7, 8, 9] += vsw      # Drains to VSW
q_low[4] += gate_l               # Gate to GATE_L
q_low[1, 2, 3] += gnd             # Sources to GND

# High dv/dt loop decoupling: 8 capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
