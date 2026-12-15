from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input rail
vsw    = Net("VSW")       # Switching phase output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series between drive input and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10k")   # GATE_H -> QH gate
r_gl = R_0805(value="10k")   # GATE_L -> QL gate

# ============================================================
# High-side MOSFET (TO-247-3, 650V SiC)
#   pin1 = Gate, pin2 = Drain, pin3 = Source
# ============================================================
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[1] += r_gh[2]           # Gate  <- gate resistor
qh[2] += vbus_p            # Drain -> VBUS+
qh[3] += vsw               # Source -> VSW

# ============================================================
# Low-side MOSFET (TO-247-3, 650V SiC)
#   pin1 = Gate, pin2 = Drain, pin3 = Source
# ============================================================
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[1] += r_gl[2]           # Gate  <- gate resistor
ql[2] += vsw               # Drain -> VSW
ql[3] += gnd               # Source -> GND

# ============================================================
# Gate drive inputs
# ============================================================
gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# VBUS+ high-dv/dt decoupling: 8 x 100nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
