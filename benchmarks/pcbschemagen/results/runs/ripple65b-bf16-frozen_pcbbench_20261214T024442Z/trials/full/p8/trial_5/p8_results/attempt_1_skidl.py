from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V input rail
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switching-phase output node
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805     = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805     = Part("test", "C", TEMPLATE, footprint="test:C_0805")
Q_TO247_3  = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# ============================================================
# Gate resistors (series gate termination)
# ============================================================
r_gh = R_0805(value="10")   # GATE_H -> HS gate
r_gl = R_0805(value="10")   # GATE_L -> LS gate

gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# High-side MOSFET (TO-247-3): Drain -> VBUS+, Source -> VSW
# ============================================================
q_hi = Q_TO247_3()
q_hi[1] += r_gh[2]      # Gate  <- gate resistor
q_hi[2] += vbus_p       # Drain -> VBUS+
q_hi[3] += vsw          # Source -> VSW

# ============================================================
# Low-side MOSFET (TO-247-3): Drain -> VSW, Source -> GND
# ============================================================
q_lo = Q_TO247_3()
q_lo[1] += r_gl[2]      # Gate  <- gate resistor
q_lo[2] += vsw          # Drain -> VSW
q_lo[3] += gnd          # Source -> GND

# ============================================================
# VBUS+ decoupling: 8 x 100 nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
