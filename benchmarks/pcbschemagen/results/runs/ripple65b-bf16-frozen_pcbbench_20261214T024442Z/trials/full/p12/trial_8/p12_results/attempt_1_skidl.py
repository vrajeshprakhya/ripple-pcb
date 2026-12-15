from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd    = Net("GND")

# ---------------------------------------------------------------
# MOSFET template (BSC052N08NS5, TDSON-8, 80V)
# Pins: 1,2,3 = Source | 4 = Gate | 5,6,7,8,9 = Drain
# ---------------------------------------------------------------
Q_TOLL = Part("test", "BSC052N08NS5", TEMPLATE, footprint="test:BSC052N08NS5")

# High-side MOSFET
q1 = Q_TOLL()
vbus += q1[5, 6, 7, 8, 9]      # Drain pins -> VBUS+
q1[1, 2, 3] += vsw             # Source pins -> VSW
q1[4] += gate_h                # Gate -> GATE_H

# Low-side MOSFET
q2 = Q_TOLL()
vsw += q2[5, 6, 7, 8, 9]       # Drain pins -> VSW
q2[1, 2, 3] += gnd             # Source pins -> GND
q2[4] += gate_l                # Gate -> GATE_L

# ---------------------------------------------------------------
# Gate resistors (series gate termination)
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10")
r2 = R_0805(value="10")

gate_h += r1[1]
r1[2] += q1[4]

gate_l += r2[1]
r2[2] += q2[4]

# ---------------------------------------------------------------
# High dv/dt decoupling: 8x 100nF from VBUS+ to GND
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
