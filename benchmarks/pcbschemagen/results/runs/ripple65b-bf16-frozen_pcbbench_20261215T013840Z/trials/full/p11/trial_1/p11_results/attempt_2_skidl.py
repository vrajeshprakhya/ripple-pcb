from skidl import *

# ----------------------------
# Nets
# ----------------------------
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin-source reference nets (kept separate from power source nets)
ks_h   = Net("KS_H")
ks_l   = Net("KS_L")

# ----------------------------
# Templates
# ----------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ----------------------------
# High-side TOLT MOSFET (IMT65R033M2H)
#   Pins: 1=G, 2=KS, 3-9=S, 10-12=D
# ----------------------------
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
qh[1] += gate_h                       # Gate -> GATE_H (via resistor below)
qh[2] += ks_h                         # Kelvin Source -> dedicated KS_H net
qh[3,4,5,6,7,8,9] += vsw              # All power Source pins -> VSW
qh[10,11,12] += vbus                  # All Drain pins -> VBUS+

# ----------------------------
# Low-side TOLT MOSFET (IMT65R033M2H)
# ----------------------------
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql[1] += gate_l                       # Gate -> GATE_L (via resistor below)
ql[2] += ks_l                         # Kelvin Source -> dedicated KS_L net
ql[3,4,5,6,7,8,9] += gnd              # All power Source pins -> GND
ql[10,11,12] += vsw                   # All Drain pins -> VSW

# ----------------------------
# Gate resistors (series, 10 ohm)
# ----------------------------
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h += rg_h[1]
rg_h[2] += qh[1]

gate_l += rg_l[1]
rg_l[2] += ql[1]

# ----------------------------
# VBUS+ decoupling: 8x 100nF (high dv/dt loop)
# ----------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
