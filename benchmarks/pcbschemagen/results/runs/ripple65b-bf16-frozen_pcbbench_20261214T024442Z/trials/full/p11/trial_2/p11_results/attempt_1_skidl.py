from skidl import *

# ============================================================
# Nets
# ============================================================
vbus  = Net("VBUS+")     # 400 V DC bus input
vsw   = Net("VSW")       # Half-bridge output (switch node)
gnd   = Net("GND")       # Power ground
gate_h = Net("GATE_H")   # High-side gate drive input
gate_l = Net("GATE_L")   # Low-side gate drive input

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side MOSFET (TOLT, IMLT65R015M2H)
#   Pins 1-6  : Source
#   Pin  7    : Kelvin Source (KS)
#   Pin  8    : Gate
#   Pins 9-16 : Drain (tab)
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus   # Drain pins -> VBUS+
q1[1,2,3,4,5,6]             += vsw   # Source pins -> VSW
q1[7]                       += vsw   # Kelvin source -> VSW (driver return)

# ============================================================
# Low-side MOSFET (TOLT, IMLT65R015M2H)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw    # Drain pins -> VSW
q2[1,2,3,4,5,6]             += gnd   # Source pins -> GND
q2[7]                       += gnd   # Kelvin source -> GND (driver return)

# ============================================================
# Gate resistors (10 ohm series termination)
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[8]          # GATE_H -> 10R -> Q1 gate

gate_l += r_gl[1]
r_gl[2] += q2[8]          # GATE_L -> 10R -> Q2 gate

# ============================================================
# VBUS decoupling bank (>= 8 required for high dv/dt loop)
# 10 x 100 nF, each from VBUS+ to GND
# ============================================================
for i in range(10):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
