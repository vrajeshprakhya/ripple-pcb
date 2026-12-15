from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V DC bus input
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# Dedicated Kelvin-source return nets (low-inductance gate loop return)
vsw_ks = Net("VSW_KS")    # High-side Kelvin source return
gnd_ks = Net("GND_KS")    # Low-side Kelvin source return

# ============================================================
# High-side SiC MOSFET (TO-247-4)
# IMZA65R015M2H: 650V 15mohm, pins: 1=D, 2=S, 3=KS, 4=G
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus_p   # Drain -> VBUS+
q1[2] += vsw      # Power Source -> switch node
q1[3] += vsw_ks   # Kelvin Source -> dedicated low-inductance return net
q1[4] += gate_h   # Gate -> GATE_H input

# ============================================================
# Low-side SiC MOSFET (TO-247-4)
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw      # Drain -> switch node
q2[2] += gnd      # Power Source -> GND
q2[3] += gnd_ks   # Kelvin Source -> dedicated low-inductance return net
q2[4] += gate_l   # Gate -> GATE_L input

# ============================================================
# Series gate resistors (10 ohm) for gate-loop damping
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# High dv/dt decoupling: 8x 100nF between VBUS+ and GND
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
