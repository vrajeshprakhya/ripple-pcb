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

# Dedicated power-source nets (bulk path)
src_h = Net("SRC_H")      # High-side power source
src_l = Net("SRC_L")      # Low-side power source

# Dedicated Kelvin-source nets (clean, low-inductance VS/GND2 reference)
ks_h = Net("KS_H")        # High-side Kelvin source
ks_l = Net("KS_L")        # Low-side Kelvin source

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
#  High-side MOSFET  (TOLT, top-side cooled, Kelvin source)
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q1[9,10,11,12,13,14,15,16] += vsw
# Power Source pins 1-6 -> SRC_H
q1[1,2,3,4,5,6] += src_h
# Bulk: SRC_H ties to VBUS+
src_h += vbus_p
# Kelvin Source pin 7 -> dedicated KS_H net (NOT the power source net)
q1[7] += ks_h
# Gate pin 8 -> driven through gate resistor below

# ============================================================
#  Low-side MOSFET  (TOLT, top-side cooled, Kelvin source)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Power Source pins 1-6 -> SRC_L
q2[1,2,3,4,5,6] += src_l
# Bulk: SRC_L ties to GND
src_l += gnd
# Kelvin Source pin 7 -> dedicated KS_L net (NOT the power source net)
q2[7] += ks_l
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
r_gd_h[2] += src_h
q2[8] += r_gd_l[1]
r_gd_l[2] += src_l

# ============================================================
#  VBUS decoupling: 8 x 100 nF between VBUS+ and GND
#  (high dv/dt commutation loop)
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
