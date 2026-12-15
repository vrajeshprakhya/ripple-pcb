from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd    = Net("GND")

# Kelvin source nets - dedicated low-inductance return paths to
# the gate driver GND2/VS. These MUST be separate from the power
# source nets per the Kelvin source rule.
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# ============================================================
# High-side MOSFET  (TOLL 650V SiC)
#   D (10,11,12) -> VBUS+
#   S (3..9)     -> VSW
#   KS (2)       -> KS_H   (separate Kelvin net, NOT tied to VSW directly)
#   G  (1)       -> GATE_H
# ============================================================
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] += gate_h
q1[2] += ks_h                          # Kelvin Source -> dedicated KS net
q1[3, 4, 5, 6, 7, 8, 9] += vsw         # All power Source pins -> VSW
q1[10, 11, 12] += vbus_p               # All Drain pins -> VBUS+

# ============================================================
# Low-side MOSFET  (TOLL 650V SiC)
#   D (10,11,12) -> VSW
#   S (3..9)     -> GND
#   KS (2)       -> KS_L   (separate Kelvin net, NOT tied to GND directly)
#   G  (1)       -> GATE_L
# ============================================================
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] += gate_l
q2[2] += ks_l                          # Kelvin Source -> dedicated KS net
q2[3, 4, 5, 6, 7, 8, 9] += gnd         # All power Source pins -> GND
q2[10, 11, 12] += vsw                  # All Drain pins -> VSW

# ============================================================
# VBUS+ high-dv/dt decoupling: 8x 100nF between VBUS+ and GND
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
