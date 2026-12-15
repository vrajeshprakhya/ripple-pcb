from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 48 V DC bus input (high-side rail)
vsw    = Net("VSW")       # Half-bridge switching output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # External high-side gate drive
gate_l = Net("GATE_L")    # External low-side gate drive

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
Q_NCH   = Part("test", "BSC052N08NS5", TEMPLATE, footprint="test:BSC052N08NS5")
R_0805  = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805  = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Gate resistors (Gate Resistor Rule: driver -> R -> gate)
# ------------------------------------------------------------------
r_gh = R_0805(value="10k")   # GATE_H series gate resistor
r_gl = R_0805(value="10k")   # GATE_L series gate resistor

# ------------------------------------------------------------------
# High-side MOSFET (Q1)
#   Drain -> VBUS+   Source -> VSW
# ------------------------------------------------------------------
q1 = Q_NCH()
q1[1, 2, 3] += vsw           # Source pins (1,2,3) -> VSW
q1[5, 6, 7, 8, 9] += vbus_p  # Drain pins (5,6,7,8,9) -> VBUS+
q1[4] += r_gh[1]             # Gate through series resistor
r_gh[2] += gate_h            # External high-side gate drive

# ------------------------------------------------------------------
# Low-side MOSFET (Q2)
#   Drain -> VSW   Source -> GND
# ------------------------------------------------------------------
q2 = Q_NCH()
q2[1, 2, 3] += gnd           # Source pins -> GND
q2[5, 6, 7, 8, 9] += vsw     # Drain pins -> VSW
q2[4] += r_gl[1]             # Gate through series resistor
r_gl[2] += gate_l            # External low-side gate drive

# ------------------------------------------------------------------
# VBUS high-dv/dt decoupling: >= 8 x 100 nF from VBUS+ to GND
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
