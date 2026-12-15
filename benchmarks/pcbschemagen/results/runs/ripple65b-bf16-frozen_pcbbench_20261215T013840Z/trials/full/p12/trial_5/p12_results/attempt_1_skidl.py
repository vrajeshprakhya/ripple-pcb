from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Half-bridge MOSFETs  (BSC052N08NS5, TDSON-8 / QFN-8)
#   Pins 1,2,3 = Source
#   Pin  4     = Gate
#   Pins 5,6,7,8,9 = Drain (tab)
# ============================================================
q1 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")  # High-side
q2 = Part("test", "BSC052N08NS5", footprint="test:BSC052N08NS5")  # Low-side

# High-side: Drain -> VBUS+, Source -> VSW
q1[5, 6, 7, 8, 9] += vbus
q1[1, 2, 3]       += vsw

# Low-side: Drain -> VSW, Source -> GND
q2[5, 6, 7, 8, 9] += vsw
q2[1, 2, 3]       += gnd

# ============================================================
# Gate drive: series gate resistors (Gate Resistor Rule)
# ============================================================
r_gh = R_0805(value="10")   # High-side gate series resistor
r_gl = R_0805(value="10")   # Low-side gate series resistor

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# Gate pull-downs (keep MOSFETs off when inputs float)
# ============================================================
r_pdh = R_0805(value="10k")
r_pdl = R_0805(value="10k")

q1[4] += r_pdh[1]
r_pdh[2] += gnd

q2[4] += r_pdl[1]
r_pdl[2] += gnd

# ============================================================
# VBUS decoupling: >= 8 caps for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
