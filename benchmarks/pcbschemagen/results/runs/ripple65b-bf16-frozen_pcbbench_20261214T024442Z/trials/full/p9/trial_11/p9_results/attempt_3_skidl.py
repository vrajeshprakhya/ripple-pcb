from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")       # DC bus positive
gnd    = Net("GND")         # Power ground
vsw    = Net("VSW")         # Main switch node (power path)
gate_h = Net("GATE_H")      # External high-side gate drive
gate_l = Net("GATE_L")      # External low-side gate drive

# Dedicated Kelvin-source return nets (separate from power source pins)
vsw_ks = Net("VSW_KS")      # High-side Kelvin source return
gnd_ks = Net("GND_KS")      # Low-side Kelvin source return

# ============================================================
# Templates
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# ============================================================
# High-side SiC MOSFET (TO-247-4)
# IMZA65R015M2H pinout: 1=D, 2=S, 3=KS, 4=G
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus       # Drain -> VBUS+
q1[2] += vsw        # Source -> main switch node (power path)
q1[3] += vsw_ks     # Kelvin Source -> dedicated gate-return net
q1[4] += gate_h     # Gate -> GATE_H

# ============================================================
# Low-side SiC MOSFET (TO-247-4)
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw        # Drain -> main switch node
q2[2] += gnd        # Source -> power ground
q2[3] += gnd_ks     # Kelvin Source -> dedicated gate-return net
q2[4] += gate_l     # Gate -> GATE_L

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
