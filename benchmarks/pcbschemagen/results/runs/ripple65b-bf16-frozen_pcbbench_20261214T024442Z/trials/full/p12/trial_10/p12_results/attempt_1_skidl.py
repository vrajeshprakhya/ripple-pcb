from skidl import *

# ===================== Nets =====================
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ===================== Templates =====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ===================== High-side MOSFET (Q1) =====================
# Source -> VBUS+, Drain -> VSW, Gate -> GATE_H
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q1[1, 2, 3]        += vbus      # Source pins -> VBUS+
q1[5, 6, 7, 8, 9]  += vsw       # Drain pins -> VSW
q1[4]              += gate_h    # Gate -> GATE_H (through series R below)

# ===================== Low-side MOSFET (Q2) =====================
# Source -> GND, Drain -> VSW, Gate -> GATE_L
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")
q2[1, 2, 3]        += gnd       # Source pins -> GND
q2[5, 6, 7, 8, 9]  += vsw       # Drain pins -> VSW
q2[4]              += gate_l    # Gate -> GATE_L (through series R below)

# ===================== Gate series resistors =====================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")
gate_h += r_gh[1]
r_gh[2] += q1[4]
gate_l += r_gl[1]
r_gl[2] += q2[4]

# ===================== Gate pull-down resistors =====================
r_pd1 = R_0805(value="10k")
r_pd2 = R_0805(value="10k")
q1[4] += r_pd1[1]
r_pd1[2] += gnd
q2[4] += r_pd2[1]
r_pd2[2] += gnd

# ===================== 8x decoupling caps on VBUS+ =====================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
