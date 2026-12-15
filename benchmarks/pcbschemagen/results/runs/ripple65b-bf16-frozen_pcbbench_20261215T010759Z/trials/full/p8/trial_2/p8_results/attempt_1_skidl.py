from skidl import *

# ---------- Nets ----------
vbus_p = Net("VBUS+")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw    = Net("VSW")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------- High-side MOSFET (TO-247-3) ----------
# Pins: 1=G, 2=D, 3=S
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[1] += gate_h          # Gate
q1[2] += vbus_p          # Drain -> VBUS+
q1[3] += vsw             # Source -> switching node

# ---------- Low-side MOSFET (TO-247-3) ----------
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[1] += gate_l          # Gate
q2[2] += vsw             # Drain -> switching node
q2[3] += gnd             # Source -> GND

# ---------- Gate resistors ----------
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[1]

gate_l += r_gl[1]
r_gl[2] += q2[1]

# ---------- VBUS decoupling (>= 8 caps for high dv/dt loop) ----------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
