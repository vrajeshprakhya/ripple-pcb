from skidl import *

# ==============================
# Nets (signals and power rails)
# ==============================
vbus   = Net("VBUS+")     # 400 V DC bus input
vsw    = Net("VSW")       # Switching phase output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ==============================
# Passive templates
# ==============================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==============================
# High-side MOSFET (TO-247-3, 650V SiC)
# ==============================
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[1] += gate_h   # Gate  -> driven via series resistor below
qh[2] += vbus     # Drain -> VBUS+
qh[3] += vsw      # Source -> switching node

# ==============================
# Low-side MOSFET (TO-247-3, 650V SiC)
# ==============================
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[1] += gate_l   # Gate  -> driven via series resistor below
ql[2] += vsw      # Drain -> switching node
ql[3] += gnd      # Source -> GND

# ==============================
# Gate resistors (series, 10k) - Gate Resistor Rule
# ==============================
rh = R_0805(value="10k")
rh[1] += gate_h
rh[2] += qh[1]

rl = R_0805(value="10k")
rl[1] += gate_l
rl[2] += ql[1]

# ==============================
# VBUS decoupling: >= 8 caps for high dv/dt loop (VBUS Decoupling Rule)
# ==============================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
