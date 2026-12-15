from skidl import *

# Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# MOSFETs (BSC052N08NS5, 80V, suitable for 48V)
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")  # High-side
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")  # Low-side

# High-side MOSFET connections
q1[5,6,7,8,9] += vbus   # Drain pins to VBUS+
q1[1,2,3] += vsw        # Source pins to VSW

# Low-side MOSFET connections
q2[5,6,7,8,9] += vsw    # Drain pins to VSW
q2[1,2,3] += gnd        # Source pins to GND

# Gate resistors
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
gate_h += r1[1]
r1[2] += q1[4]
gate_l += r2[1]
r2[2] += q2[4]

# Decoupling capacitors (8x 100nF between VBUS+ and GND)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
