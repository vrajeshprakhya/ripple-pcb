from skidl import *

# Define Nets
vbus = Net("VBUS+")
vsw  = Net("VSW")
gnd  = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate MOSFETs
# High-Side MOSFET
q_hs = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_hs[5, 6, 7, 8, 9] += vbus    # Drains to VBUS+
q_hs[1, 2, 3] += vsw           # Sources to VSW
q_hs[4] += gate_h              # Gate to GATE_H

# Low-Side MOSFET
q_ls = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_ls[5, 6, 7, 8, 9] += vsw     # Drains to VSW
q_ls[1, 2, 3] += gnd           # Sources to GND
q_ls[4] += gate_l              # Gate to GATE_L

# High dv/dt Decoupling: 8 capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
