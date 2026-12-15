from skidl import *

# Define nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
qh = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
qh[4] += gate_h                # Gate
qh[1, 2, 3] += vsw             # Source
qh[5, 6, 7, 8, 9] += vbus      # Drain

# Low-Side MOSFET
ql = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
ql[4] += gate_l                # Gate
ql[1, 2, 3] += gnd             # Source
ql[5, 6, 7, 8, 9] += vsw        # Drain

# High dv/dt loop decoupling: 8 capacitors between VBUS+ and GND
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
