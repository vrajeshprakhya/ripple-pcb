from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V DC bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switching phase output
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Power MOSFETs - TO-247-3, 650V SiC (IMW65R015M2H)
# Pinout: 1 = Gate, 2 = Drain, 3 = Source
# ============================================================
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # High-side
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # Low-side

# High-side: Drain -> VBUS+, Source -> VSW, Gate -> GATE_H
q1[1] += gate_h
q1[2] += vbus_p
q1[3] += vsw

# Low-side: Drain -> VSW, Source -> GND, Gate -> GATE_L
q2[1] += gate_l
q2[2] += vsw
q2[3] += gnd

# ============================================================
# Gate series resistors (gate drive path)
# ============================================================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
r_gh[2] += q1[1]

gate_l += r_gl[1]
r_gl[2] += q2[1]

# ============================================================
# Gate pull-down resistors (safe state: FETs OFF)
# ============================================================
r_pd1 = R_0805(value="10k")
r_pd2 = R_0805(value="10k")

q1[1] += r_pd1[1]
r_pd1[2] += gnd

q2[1] += r_pd2[1]
r_pd2[2] += gnd

# ============================================================
# VBUS decoupling - 8 x 100nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
