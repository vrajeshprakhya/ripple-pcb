from skidl import *

# ---------------- Nets ----------------
vbus  = Net("VBUS+")     # 400 V input bus
gnd   = Net("GND")       # Power ground
gate_h = Net("GATE_H")   # High-side gate drive input
gate_l = Net("GATE_L")   # Low-side gate drive input
vsw   = Net("VSW")       # Switching-phase output

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate resistors ----------------
r_gh = R_0805(value="10k")   # GATE_H -> q1 gate
r_gl = R_0805(value="10k")   # GATE_L -> q2 gate

# ---------------- MOSFETs (TO-247-3 SiC, 650 V) ----------------
# Pin map: 1=G, 2=D, 3=S
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # High-side
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # Low-side

# ---------------- High-side switch: VBUS+ -> VSW ----------------
q1[2] += vbus          # Drain to VBUS+
q1[3] += vsw           # Source to VSW
r_gh[1] += gate_h      # GATE_H input
r_gh[2] += q1[1]       # Gate resistor -> gate

# ---------------- Low-side switch: VSW -> GND ----------------
q2[2] += vsw           # Drain to VSW
q2[3] += gnd           # Source to GND
r_gl[1] += gate_l      # GATE_L input
r_gl[2] += q2[1]       # Gate resistor -> gate

# ---------------- VBUS decoupling (>= 8 caps for high dv/dt) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
