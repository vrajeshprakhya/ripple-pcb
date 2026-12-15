from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd = Net("GND")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
qh = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
qh[4] += gate_h              # Gate
qh[1, 2, 3] += vsw           # Source -> Output
qh[5, 6, 7, 8, 9] += vbus_p  # Drain -> VBUS+

# Low-Side MOSFET
ql = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
ql[4] += gate_l              # Gate
ql[1, 2, 3] += gnd            # Source -> GND
ql[5, 6, 7, 8, 9] += vsw      # Drain -> Output

# High dv/dt Decoupling Capacitors (8 required)
for i in range(8):
    cap = C_0805(value="100nF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
