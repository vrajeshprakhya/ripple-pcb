from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400V bus input
vsw    = Net("VSW")       # Half-bridge output (power switch node)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # External high-side gate drive input
gate_l = Net("GATE_L")    # External low-side gate drive input
# Dedicated Kelvin-source reference nets (separate from power source path)
vsw_ks = Net("VSW_KS")    # High-side Kelvin source reference
gnd_ks = Net("GND_KS")    # Low-side Kelvin source reference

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
#   Pin 1    = Gate
#   Pin 2    = Kelvin Source
#   Pins 3-9 = Source (all tied)
#   Pins 10-12 = Drain (all tied)
# ============================================================
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] = r_gh[2]                     # Gate <- series resistor
q1[2] += vsw_ks                     # Kelvin Source -> dedicated KS net (NOT power source)
q1[3, 4, 5, 6, 7, 8, 9] += vsw      # All Source pins -> power switch node VSW
q1[10, 11, 12] += vbus              # All Drain pins -> VBUS+

# ============================================================
# Low-side TOLL MOSFET (IMT65R033M2H)
# ============================================================
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] = r_gl[2]                     # Gate <- series resistor
q2[2] += gnd_ks                     # Kelvin Source -> dedicated KS net (NOT power source)
q2[3, 4, 5, 6, 7, 8, 9] += gnd      # All Source pins -> power ground
q2[10, 11, 12] += vsw               # All Drain pins -> power switch node VSW

# ============================================================
# External gate drive inputs
# ============================================================
gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# VBUS decoupling capacitors (>= 8 required for high dv/dt loop)
# 10 x 100nF between VBUS+ and GND
# ============================================================
for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
