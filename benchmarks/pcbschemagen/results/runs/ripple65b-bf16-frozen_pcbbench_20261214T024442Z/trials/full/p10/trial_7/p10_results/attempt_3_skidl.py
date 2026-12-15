from skidl import *

# ============================================================
# Nets
# ============================================================
vbus     = Net("VBUS+")      # 400V bus input
vsw      = Net("VSW")        # Half-bridge output (power switch node)
gnd      = Net("GND")        # Power ground
gate_h   = Net("GATE_H")     # External high-side gate drive input
gate_l   = Net("GATE_L")     # External low-side gate drive input

# Dedicated Kelvin-source nets (low-inductance driver return path)
# These are separate from the power source nets per the Kelvin rule.
vsw_ks1  = Net("VSW_KS1")    # Q1 (high-side) Kelvin source return
gnd_ks2  = Net("GND_KS2")    # Q2 (low-side) Kelvin source return

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Series gate resistors (Gate Resistor Rule)
# ============================================================
r_gh = R_0805(value="10k")   # GATE_H -> Q1 gate
r_gl = R_0805(value="10k")   # GATE_L -> Q2 gate

# ============================================================
# High-side TOLL MOSFET (IMT65R033M2H)
#   Pin 1      = Gate
#   Pin 2      = Kelvin Source  -> dedicated VSW_KS1 net
#   Pins 3-9   = Source         -> VSW power net
#   Pins 10-12 = Drain          -> VBUS+
# ============================================================
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] += r_gh[2]                       # Gate <- series resistor
q1[2] += vsw_ks1                       # Kelvin Source -> dedicated KS net
q1[3, 4, 5, 6, 7, 8, 9] += vsw         # All power Source pins -> VSW
q1[10, 11, 12] += vbus                 # All Drain pins -> VBUS+

# ============================================================
# Low-side TOLL MOSFET (IMT65R033M2H)
# ============================================================
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] += r_gl[2]                       # Gate <- series resistor
q2[2] += gnd_ks2                       # Kelvin Source -> dedicated KS net
q2[3, 4, 5, 6, 7, 8, 9] += gnd         # All power Source pins -> GND
q2[10, 11, 12] += vsw                  # All Drain pins -> VSW

# ============================================================
# External gate drive inputs
# ============================================================
gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# Kelvin return tie-off (driver return path to Kelvin source)
# The external driver return is expected on these nets.
# ============================================================
# High-side driver return (VSS) ties to Q1 Kelvin source
# Low-side driver return (GND2) ties to Q2 Kelvin source
# (No gate driver IC instantiated per task requirement.)

# ============================================================
# VBUS decoupling capacitors (>= 8 required for high dv/dt loop)
# 10 x 100nF between VBUS+ and GND
# ============================================================
for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
