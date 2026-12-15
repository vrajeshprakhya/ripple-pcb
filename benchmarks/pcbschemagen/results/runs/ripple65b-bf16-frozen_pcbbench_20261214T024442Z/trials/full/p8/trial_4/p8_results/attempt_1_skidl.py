from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input bus (positive)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switching phase output
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates for passives
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET (TO-247-3, 650 V SiC)
#   Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
# ============================================================
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += gate_h      # Gate   -> GATE_H (through series resistor below)
q1[2] += vbus_p      # Drain  -> VBUS+ (400 V rail)
q1[3] += vsw         # Source -> VSW (switching node)

# ============================================================
# Low-side MOSFET (TO-247-3, 650 V SiC)
# ============================================================
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += gate_l      # Gate   -> GATE_L (through series resistor below)
q2[2] += vsw         # Drain  -> VSW (switching node)
q2[3] += gnd         # Source -> GND

# ============================================================
# Gate resistors (series between gate-drive input and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
r_gh[2] += q1[1]

gate_l += r_gl[1]
r_gl[2] += q2[1]

# ============================================================
# VBUS high-dv/dt decoupling: 8x 100 nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
