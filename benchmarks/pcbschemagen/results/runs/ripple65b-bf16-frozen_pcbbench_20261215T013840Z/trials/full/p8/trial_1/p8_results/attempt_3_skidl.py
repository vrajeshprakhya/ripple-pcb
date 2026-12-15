from skidl import *

# ---------------- Nets ----------------
vbus_p = Net("VBUS+")     # 400 V input bus
vsw    = Net("VSW")       # switching-phase output node
gnd    = Net("GND")       # power ground
gate_h = Net("GATE_H")    # high-side gate drive input
gate_l = Net("GATE_L")    # low-side gate drive input

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate resistors (series, 10 ohm) ----------------
rg_hs = R_0805(value="10")
rg_ls = R_0805(value="10")

# ---------------- Power MOSFETs (TO-247-3, 650V SiC) ----------------
# High-side MOSFET: Drain -> VBUS+, Source -> VSW, Gate -> rg_hs
q_hs = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hs[2] += vbus_p          # Drain
q_hs[3] += vsw             # Source -> switch node
q_hs[1] += rg_hs[2]        # Gate <- gate resistor

# Low-side MOSFET: Drain -> VSW, Source -> GND, Gate -> rg_ls
q_ls = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_ls[2] += vsw             # Drain
q_ls[3] += gnd             # Source -> power ground
q_ls[1] += rg_ls[2]        # Gate <- gate resistor

# ---------------- Gate drive inputs ----------------
gate_h += rg_hs[1]
gate_l += rg_ls[1]

# ---------------- VBUS+ decoupling (>= 8 caps for high dv/dt loop) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
