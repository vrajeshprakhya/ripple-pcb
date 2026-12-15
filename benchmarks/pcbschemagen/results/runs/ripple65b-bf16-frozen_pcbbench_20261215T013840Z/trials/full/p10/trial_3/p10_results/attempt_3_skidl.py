from skidl import *

# ============================================================
# TOLL MOSFET Half-Bridge Stage with Kelvin Source Connection
# VBUS+ = 400V, GATE_H / GATE_L = logic inputs, VSW = switch node
# ============================================================

# ---------------- Nets ----------------
vbus     = Net("VBUS+")
gate_h   = Net("GATE_H")
gate_l   = Net("GATE_L")
vsw      = Net("VSW")        # power switch node
vsw_ks   = Net("VSW_KS")     # high-side Kelvin source return
gnd      = Net("GND")        # power ground
gnd_ks   = Net("GND_KS")     # low-side Kelvin source return

# ---------------- Templates ----------------
R_0805  = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805  = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- High-side TOLL MOSFET ----------------
# IMT65R033M2H pinout: 1=G, 2=KS, 3..9=S (source), 10..12=D (drain)
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# Drain (10,11,12) -> VBUS+
q1[10,11,12] += vbus
# Source (3-9) -> VSW
q1[3,4,5,6,7,8,9] += vsw
# Kelvin Source (2) -> dedicated KS net (NOT the power source net)
q1[2] += vsw_ks

# ---------------- Low-side TOLL MOSFET ----------------
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# Drain (10,11,12) -> VSW
q2[10,11,12] += vsw
# Source (3-9) -> GND (power ground)
q2[3,4,5,6,7,8,9] += gnd
# Kelvin Source (2) -> dedicated KS net (NOT the power source net)
q2[2] += gnd_ks

# ---------------- Gate resistors ----------------
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]
r_gh[2] += q1[1]      # GATE_H -> 10k -> high-side gate

gate_l += r_gl[1]
r_gl[2] += q2[1]      # GATE_L -> 10k -> low-side gate

# ---------------- Gate-source pull-down resistors ----------------
r_gss1 = R_0805(value="10k")
r_gss2 = R_0805(value="10k")

q1[1] += r_gss1[1]
r_gss1[2] += vsw_ks   # high-side gate pull-down to Kelvin source

q2[1] += r_gss2[1]
r_gss2[2] += gnd_ks   # low-side gate pull-down to Kelvin source

# ---------------- Decoupling capacitors (>=8 required) ----------------
# 8x 100nF from VBUS+ to GND for high dv/dt loop
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

# ---------------- DC-link bulk capacitors ----------------
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
for i in range(2):
    c = C_film(value="1uF")
    c[1] += vbus
    c[2] += gnd

ERC()
