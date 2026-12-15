from skidl import *

# ============================
# Nets
# ============================
vbus_p = Net("VBUS+")     # 400V DC bus input
vsw    = Net("VSW")       # Switching node output
gnd    = Net("GND")       # Power ground

gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================
# MOSFETs (TO-247-3, 650V SiC)
# ============================
# High-side switch: Drain -> VBUS+, Source -> VSW, Gate -> GATE_H
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[1] += gate_h          # Pin 1: Gate
q_hs[2] += vbus_p          # Pin 2: Drain
q_hs[3] += vsw             # Pin 3: Source

# Low-side switch: Drain -> VSW, Source -> GND, Gate -> GATE_L
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[1] += gate_l          # Pin 1: Gate
q_ls[2] += vsw             # Pin 2: Drain
q_ls[3] += gnd             # Pin 3: Source

# ============================
# Gate resistors (series to MOSFET gates)
# ============================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

r_gh = R_0805(value="10k")   # High-side gate resistor
r_gl = R_0805(value="10k")   # Low-side gate resistor

gate_h += r_gh[1]
r_gh[2] += q_hs[1]

gate_l += r_gl[1]
r_gl[2] += q_ls[1]

# ============================
# VBUS decoupling (>= 8 caps for high dv/dt loop)
# ============================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
