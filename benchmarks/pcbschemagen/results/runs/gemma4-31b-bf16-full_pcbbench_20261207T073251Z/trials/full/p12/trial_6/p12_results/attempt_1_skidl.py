from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
qh = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
ql = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")

# High-Side MOSFET Connections
qh[4] += gate_h                # Gate
qh[1, 2, 3] += vsw             # Source -> Output
qh[5, 6, 7, 8, 9] += vbus_p    # Drain -> VBUS+

# Low-Side MOSFET Connections
ql[4] += gate_l                # Gate
ql[1, 2, 3] += gnd             # Source -> GND
ql[5, 6, 7, 8, 9] += vsw        # Drain -> Output

# High dv/dt Decoupling: 8 capacitors between VBUS+ and GND
for i in range(8):
    cap = C_0805(value="100nF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
