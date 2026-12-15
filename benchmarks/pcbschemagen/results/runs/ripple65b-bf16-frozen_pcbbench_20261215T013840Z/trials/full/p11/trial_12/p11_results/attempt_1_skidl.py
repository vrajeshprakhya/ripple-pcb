from skidl import *

# ============================================================
#  TOLT Top-Side-Cooled SiC MOSFET Half-Bridge with Kelvin Source
#  Bus: 400 V   |   Inputs: VBUS+, GATE_H, GATE_L   |   Output: VSW
# ============================================================

# ---------------- Nets ----------------
vbus_p = Net("VBUS+")     # 400 V DC bus input
vsw    = Net("VSW")       # Switch node (half-bridge output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  High-side MOSFET  (TOLT, top-side cooled, Kelvin source)
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q1[9,10,11,12,13,14,15,16] += vsw
# Source pins 1-6 -> VBUS+
q1[1,2,3,4,5,6] += vbus_p
# Kelvin Source pin 7 -> VBUS+ (clean source return)
q1[7] += vbus_p
# Gate pin 8 -> driven through gate resistor below

# ============================================================
#  Low-side MOSFET  (TOLT, top-side cooled, Kelvin source)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Source pins 1-6 -> GND
q2[1,2,3,4,5,6] += gnd
# Kelvin Source pin 7 -> GND (clean source return)
q2[7] += gnd
# Gate pin 8 -> driven through gate resistor below

# ============================================================
#  Gate drive resistors (series)
# ============================================================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")
gate_h += r_gh[1]
r_gh[2] += q1[8]
gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================================
#  Gate pull-down resistors (gate -> source, 10k)
# ============================================================
r_gd_h = R_0805(value="10k")
r_gd_l = R_0805(value="10k")
q1[8] += r_gd_h[1]
r_gd_h[2] += vbus_p
q2[8] += r_gd_l[1]
r_gd_l[2] += gnd

# ============================================================
#  VBUS decoupling: 8 x 100 nF between VBUS+ and GND
#  (high dv/dt commutation loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
