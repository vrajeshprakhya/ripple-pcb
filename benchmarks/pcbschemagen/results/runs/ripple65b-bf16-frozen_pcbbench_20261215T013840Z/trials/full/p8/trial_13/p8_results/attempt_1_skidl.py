from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus  = Net("VBUS+")     # 400 V DC input
vsw   = Net("VSW")       # Switching node / half-bridge output
gate_h = Net("GATE_H")   # High-side gate drive input
gate_l = Net("GATE_L")   # Low-side gate drive input
pgnd  = Net("PGND")      # Power ground reference

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# High-side MOSFET (TO-247-3): Drain=VBUS+, Source=VSW, Gate=GATE_H
# ------------------------------------------------------------------
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += r_gh[2]      # Gate  -> series gate resistor
q1[2] += vbus         # Drain -> VBUS+
q1[3] += vsw          # Source -> VSW

# ------------------------------------------------------------------
# Low-side MOSFET (TO-247-3): Drain=VSW, Source=PGND, Gate=GATE_L
# ------------------------------------------------------------------
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += r_gl[2]      # Gate  -> series gate resistor
q2[2] += vsw          # Drain -> VSW
q2[3] += pgnd         # Source -> PGND

# ------------------------------------------------------------------
# Series gate resistors (10 ohm) between drive inputs and MOSFET gates
# ------------------------------------------------------------------
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")
r_gh[1] += gate_h
r_gl[1] += gate_l

# ------------------------------------------------------------------
# Gate pull-down resistors (10k) - fail-safe OFF when input floats
# HS: gate -> source (VSW).  LS: gate -> PGND.
# ------------------------------------------------------------------
r_gd_hs = R_0805(value="10k")
r_gd_ls = R_0805(value="10k")
r_gd_hs[1] += q1[1]
r_gd_hs[2] += vsw
r_gd_ls[1] += q2[1]
r_gd_ls[2] += pgnd

# ------------------------------------------------------------------
# VBUS high-dv/dt decoupling: 8 x 100nF between VBUS+ and PGND
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += pgnd

ERC()
