from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ============================================================
# Templates
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ============================================================
# High-side SiC MOSFET (TO-247-4)
# IMZA65R015M2H: 1=D, 2=S, 3=KS, 4=G
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus   # Drain -> VBUS+
q1[2] += vsw    # Source -> switch node
q1[3] += vsw    # Kelvin Source -> switch node (driver return)
q1[4] += gate_h # Gate -> GATE_H

# ============================================================
# Low-side SiC MOSFET (TO-247-4)
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw    # Drain -> switch node
q2[2] += gnd    # Source -> GND
q2[3] += gnd    # Kelvin Source -> GND
q2[4] += gate_l # Gate -> GATE_L

# ============================================================
# Series gate resistors (protection / damping)
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# 8 decoupling capacitors on VBUS for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
