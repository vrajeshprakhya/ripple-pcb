from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd    = Net("GND")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series between gate drive and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

# ============================================================
# High-side MOSFET  Q1
#   Drain {5,6,7,8,9} -> VBUS+
#   Source {1,2,3}    -> VSW
#   Gate 4            -> gate resistor from GATE_H
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[5, 6, 7, 8, 9] += vbus      # Drain pins -> VBUS+
q1[1, 2, 3]       += vsw       # Source pins -> VSW
q1[4]             += r_gh[2]   # Gate -> series gate resistor

# ============================================================
# Low-side MOSFET  Q2
#   Drain {5,6,7,8,9} -> VSW
#   Source {1,2,3}    -> GND
#   Gate 4            -> gate resistor from GATE_L
# ============================================================
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[5, 6, 7, 8, 9] += vsw       # Drain pins -> VSW
q2[1, 2, 3]       += gnd       # Source pins -> GND
q2[4]             += r_gl[2]   # Gate -> series gate resistor

# ============================================================
# Gate drive inputs
# ============================================================
gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# Gate pull-down resistors (safe default-off)
# ============================================================
r_pd1 = R_0805(value="10k")
r_pd2 = R_0805(value="10k")
q1[4] += r_pd1[1]
r_pd1[2] += gnd
q2[4] += r_pd2[1]
r_pd2[2] += gnd

# ============================================================
# VBUS decoupling: 8 x 100nF from VBUS+ to GND
# (required for high dv/dt loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
