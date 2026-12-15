from skidl import *

# ==================== Nets ====================
vbus   = Net("VBUS+")     # 400 V bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switching phase output (half-bridge node)
gnd    = Net("GND")       # Power ground

# ==================== Templates ====================
# TO-247-3 650V SiC MOSFET (IMW65R015M2H)
Q_TO247_3 = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# Passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Gate resistors ====================
# Series gate resistors between drive inputs and MOSFET gates
r_gh = R_0805(value="10k")    # GATE_H -> high-side gate
r_gl = R_0805(value="10k")    # GATE_L -> low-side gate

gate_h += r_gh[1]
gate_l += r_gl[1]

# ==================== High-side MOSFET ====================
# IMW65R015M2H pinout: 1=G, 2=D, 3=S
q_h = Q_TO247_3()
q_h[1] += r_gh[2]     # Gate  <- GATE_H (via 10k)
q_h[2] += vbus        # Drain -> VBUS+
q_h[3] += vsw         # Source -> VSW

# ==================== Low-side MOSFET ====================
q_l = Q_TO247_3()
q_l[1] += r_gl[2]     # Gate  <- GATE_L (via 10k)
q_l[2] += vsw         # Drain -> VSW
q_l[3] += gnd         # Source -> GND

# ==================== Bus decoupling (8x 100nF) ====================
# High dv/dt loop requires >= 8 decoupling capacitors on VBUS
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
