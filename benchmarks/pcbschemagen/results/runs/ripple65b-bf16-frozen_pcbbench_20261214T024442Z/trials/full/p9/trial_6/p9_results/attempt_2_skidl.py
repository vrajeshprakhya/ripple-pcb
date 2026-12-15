from skidl import *

# ============================================================
# Nets (input / output / power / Kelvin sense)
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Half-bridge switch node (output)
gnd    = Net("GND")       # Power ground
ks_h   = Net("KS_H")      # Kelvin source net - high side
ks_l   = Net("KS_L")      # Kelvin source net - low side

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side SiC MOSFET (TO-247-4, Kelvin source)
#   pin1 = Drain, pin2 = Source, pin3 = Kelvin Source, pin4 = Gate
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus        # Drain -> VBUS+
q1[2] += vsw         # Source -> switch node (power source net)
q1[3] += ks_h        # Kelvin Source -> dedicated KS net (NOT vsw)
q1[4] += gate_h      # Gate -> GATE_H (through series resistor below)

# ============================================================
# Low-side SiC MOSFET (TO-247-4, Kelvin source)
# ============================================================
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw         # Drain -> switch node
q2[2] += gnd         # Source -> GND (power source net)
q2[3] += ks_l        # Kelvin Source -> dedicated KS net (NOT gnd)
q2[4] += gate_l      # Gate -> GATE_L (through series resistor below)

# ============================================================
# Gate resistors (series between drive net and MOSFET gate)
# ============================================================
r_gh = R_0805(value="10k")
gate_h += r_gh[1]
r_gh[2] += q1[4]

r_gl = R_0805(value="10k")
gate_l += r_gl[1]
r_gl[2] += q2[4]

# ============================================================
# Kelvin sense return resistors: keep KS pin on its own net
# while remaining electrically referenced to the source node.
# ============================================================
r_ks_h = R_0805(value="1k")
ks_h += r_ks_h[1]
r_ks_h[2] += vsw          # KS_H -> VSW (through 1k)

r_ks_l = R_0805(value="1k")
ks_l += r_ks_l[1]
r_ks_l[2] += gnd          # KS_L -> GND (through 1k)

# ============================================================
# High dv/dt decoupling: 8 x 100 nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
