from skidl import *

# ---------------- Nets ----------------
vbus_p = Net("VBUS+")     # 400 V input rail
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node / phase output
gnd    = Net("GND")       # Power ground

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate resistors (series to each gate) ----------------
r_gh = R_0805(value="10")   # GATE_H -> high-side gate
r_gl = R_0805(value="10")   # GATE_L -> low-side gate

# ---------------- High-side MOSFET (TO-247-3) ----------------
# IMW65R015M2H pins: 1=G, 2=D, 3=S
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
qh[1] += r_gh[2]            # Gate <- series resistor
qh[2] += vbus_p             # Drain -> VBUS+
qh[3] += vsw                # Source -> switch node

# ---------------- Low-side MOSFET (TO-247-3) ----------------
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql[1] += r_gl[2]            # Gate <- series resistor
ql[2] += vsw                # Drain -> switch node
ql[3] += gnd                # Source -> power ground

# ---------------- Gate drive inputs ----------------
gate_h += r_gh[1]           # External GATE_H drives high-side gate resistor
gate_l += r_gl[1]           # External GATE_L drives low-side gate resistor

# ---------------- VBUS high-dv/dt decoupling (>=8 required) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
