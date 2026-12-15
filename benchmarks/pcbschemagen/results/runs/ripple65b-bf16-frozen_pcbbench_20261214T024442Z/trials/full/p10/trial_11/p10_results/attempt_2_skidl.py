from skidl import *

# ================= Nets =================
vbus   = Net("VBUS+")     # 400V bus input
vsw    = Net("VSW")       # Half-bridge output (power switch node)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# Dedicated Kelvin-source return nets (kept separate from the power source net)
ks_h   = Net("KS_H")      # High-side Kelvin source return (would go to isolated driver GND2)
ks_l   = Net("KS_L")      # Low-side Kelvin source return (would go to low-side driver GND2)

# ================= Templates =================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ================= Gate resistors =================
r_gh = R_0805(value="10")
gate_h += r_gh[1]

r_gl = R_0805(value="10")
gate_l += r_gl[1]

# ================= High-side MOSFET (TOLL, Kelvin source) =================
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1]                += r_gh[2]     # Gate
q1[2]                += ks_h        # Kelvin Source -> dedicated KS net (NOT VSW)
q1[3,4,5,6,7,8,9]    += vsw         # All power Source pins -> VSW
q1[10,11,12]         += vbus        # All Drain pins -> VBUS+

# ================= Low-side MOSFET (TOLL, Kelvin source) =================
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1]                += r_gl[2]     # Gate
q2[2]                += ks_l        # Kelvin Source -> dedicated KS net (NOT GND)
q2[3,4,5,6,7,8,9]    += gnd         # All power Source pins -> GND
q2[10,11,12]         += vsw         # All Drain pins -> VSW

# ================= Decoupling caps (8x 100nF across VBUS+/GND) =================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
