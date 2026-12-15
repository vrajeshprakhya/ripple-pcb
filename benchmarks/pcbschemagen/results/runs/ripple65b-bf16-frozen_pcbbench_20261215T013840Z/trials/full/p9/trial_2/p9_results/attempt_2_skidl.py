from skidl import *

# ---------------- Nets ----------------
vbus_p = Net("VBUS+")     # 400 V bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node output
gnd    = Net("GND")       # Power ground
ks_h   = Net("KS_H")      # High-side Kelvin source return (separate low-inductance net)
ks_l   = Net("KS_L")      # Low-side Kelvin source return (separate low-inductance net)

# ---------------- MOSFETs (TO-247-4 SiC, Kelvin source) ----------------
# IMZA65R015M2H pinout: 1=D(Drain), 2=S(Source), 3=KS(Kelvin Source), 4=G(Gate)
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # High-side
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # Low-side

# High-side MOSFET: Drain -> VBUS+, Source -> VSW, KS -> dedicated KS net, Gate via R
q1[1] += vbus_p
q1[2] += vsw
q1[3] += ks_h             # Kelvin source on its own low-inductance net
q1[4] += gate_h

# Low-side MOSFET: Drain -> VSW, Source -> GND, KS -> dedicated KS net, Gate via R
q2[1] += vsw
q2[2] += gnd
q2[3] += ks_l             # Kelvin source on its own low-inductance net
q2[4] += gate_l

# ---------------- Gate resistors ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ---------------- High dv/dt decoupling (8 x 100nF on VBUS+) ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
