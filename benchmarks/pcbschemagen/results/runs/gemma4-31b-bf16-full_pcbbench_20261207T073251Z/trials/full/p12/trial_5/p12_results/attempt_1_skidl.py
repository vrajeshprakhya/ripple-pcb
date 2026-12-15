from skidl import *

# Define Nets
vbus = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
qh = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
qh[4] += gate_h             # Gate
qh[1, 2, 3] += vsw          # Source pins to output
qh[5, 6, 7, 8, 9] += vbus   # Drain pins to VBUS+

# Low-Side MOSFET
ql = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
ql[4] += gate_l             # Gate
ql[1, 2, 3] += gnd          # Source pins to GND
ql[5, 6, 7, 8, 9] += vsw    # Drain pins to output

# High dv/dt Decoupling Capacitors (8 required)
for i in range(8):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
