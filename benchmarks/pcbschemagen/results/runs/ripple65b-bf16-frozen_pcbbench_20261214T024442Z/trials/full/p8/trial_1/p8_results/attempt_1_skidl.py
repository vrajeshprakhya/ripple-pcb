from skidl import *

# ---------------- Nets ----------------
vbus_p = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate resistors ----------------
r_gate_h = R_0805(value="1k")
r_gate_l = R_0805(value="1k")

# ---------------- High-side MOSFET (TO-247-3) ----------------
q_hi = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_hi[1] += r_gate_h[2]   # Gate
q_hi[2] += vbus_p        # Drain -> VBUS+
q_hi[3] += vsw           # Source -> VSW

# ---------------- Low-side MOSFET (TO-247-3) ----------------
q_lo = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_lo[1] += r_gate_l[2]   # Gate
q_lo[2] += vsw           # Drain -> VSW
q_lo[3] += gnd           # Source -> GND

# ---------------- Gate drive inputs ----------------
gate_h += r_gate_h[1]
gate_l += r_gate_l[1]

# ---------------- High dv/dt decoupling (>=8 caps on VBUS) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
