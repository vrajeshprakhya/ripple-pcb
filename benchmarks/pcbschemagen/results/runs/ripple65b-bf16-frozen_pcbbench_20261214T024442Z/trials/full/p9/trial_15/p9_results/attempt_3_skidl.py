from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS+")     # 400 V DC bus input
vsw     = Net("VSW")       # Main switch node (power path)
vsw_ks  = Net("VSW_KS")    # High-side Kelvin source (driver return ref)
gnd     = Net("GND")       # Power ground
gnd_ks  = Net("GND_KS")    # Low-side Kelvin source (driver return ref)
gate_h  = Net("GATE_H")    # High-side gate drive input
gate_l  = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (10 ohm) - define BEFORE use
# ============================================================
r_gh = R_0805(value="10")   # High-side gate series resistor
r_gl = R_0805(value="10")   # Low-side gate series resistor

# ============================================================
# MOSFETs: TO-247-4 SiC, 650 V, 15 mohm
#   Pin 1 = D (Drain)
#   Pin 2 = S (Source)
#   Pin 3 = KS (Kelvin Source)
#   Pin 4 = G (Gate)
# ============================================================
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # High-side
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")  # Low-side

# ---- High-side MOSFET ----
q1[1] += vbus        # Drain -> VBUS+
q1[2] += vsw         # Source -> main switch node
q1[3] += vsw_ks      # Kelvin Source -> dedicated driver-return net
q1[4] += r_gh[2]     # Gate -> series gate resistor

# ---- Low-side MOSFET ----
q2[1] += vsw         # Drain -> main switch node
q2[2] += gnd         # Source -> power ground
q2[3] += gnd_ks      # Kelvin Source -> dedicated driver-return net
q2[4] += r_gl[2]     # Gate -> series gate resistor

# ============================================================
# Gate drive connections (external signals through series resistors)
# ============================================================
gate_h += r_gh[1]    # GATE_H -> high-side gate resistor
gate_l += r_gl[1]    # GATE_L -> low-side gate resistor

# ============================================================
# Decoupling capacitors: >= 8 x 100 nF on VBUS for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
