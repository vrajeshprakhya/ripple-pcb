from skidl import *

# Define Nets
vbus = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
# High-Side MOSFET
q_high = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_high[4] += gate_h              # Gate
q_high[1, 2, 3] += vsw           # Source -> VSW
q_high[5, 6, 7, 8, 9] += vbus    # Drain -> VBUS+

# Low-Side MOSFET
q_low = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q_low[4] += gate_l               # Gate
q_low[1, 2, 3] += gnd             # Source -> GND
q_low[5, 6, 7, 8, 9] += vsw      # Drain -> VSW

# High dv/dt Decoupling Loop
# 8 decoupling capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_0805(value="1uF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
