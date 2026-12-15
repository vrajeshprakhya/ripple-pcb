from skidl import *

# ============================================================
# Nets (interface names fixed by the task)
# ============================================================
vbus   = Net("VBUS+")     # 400 V input bus
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# Dedicated Kelvin-source return nets (separate from power source path)
vsw_ks = Net("VSW_KS")    # HS MOSFET Kelvin source return
gnd_ks = Net("GND_KS")    # LS MOSFET Kelvin source return

# ============================================================
# Templates
# ============================================================
R_0805      = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805      = Part("test", "C", TEMPLATE, footprint="test:C_0805")
MOSFET_TOLL = Part("test", "IMT65R033M2H", TEMPLATE, footprint="test:IMT65R033M2H")

# ============================================================
# Gate resistors (series with gate drive inputs)
# ============================================================
r_gh = R_0805(value="10k")
r_gl = R_0805(value="10k")

gate_h += r_gh[1]         # GATE_H -> gate resistor
gate_l += r_gl[1]         # GATE_L -> gate resistor

# ============================================================
# High-side TOLL MOSFET (drain at VBUS+, power source at VSW,
#                           Kelvin source on its own net)
# ============================================================
q1 = MOSFET_TOLL()
q1[1]                 += r_gh[2]     # Gate via series resistor
q1[2]                 += vsw_ks      # Kelvin Source -> dedicated return net
q1[3,4,5,6,7,8,9]     += vsw         # All power Source pins -> switch node
q1[10,11,12]          += vbus        # All Drain pins -> VBUS+

# ============================================================
# Low-side TOLL MOSFET (drain at VSW, power source at GND,
#                       Kelvin source on its own net)
# ============================================================
q2 = MOSFET_TOLL()
q2[1]                 += r_gl[2]     # Gate via series resistor
q2[2]                 += gnd_ks      # Kelvin Source -> dedicated return net
q2[3,4,5,6,7,8,9]     += gnd         # All power Source pins -> power ground
q2[10,11,12]          += vsw         # All Drain pins -> switch node

# ============================================================
# VBUS high-dv/dt decoupling: 8x 100 nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
