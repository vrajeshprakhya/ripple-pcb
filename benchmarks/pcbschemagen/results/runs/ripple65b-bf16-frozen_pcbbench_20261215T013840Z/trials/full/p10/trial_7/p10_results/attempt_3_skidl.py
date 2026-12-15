from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p     = Net("VBUS+")       # 400V DC bus (input)
vsw        = Net("VSW")         # Switch node (output)
gate_h     = Net("GATE_H")      # High-side gate drive input
gate_l     = Net("GATE_L")      # Low-side gate drive input
gnd        = Net("GND")         # Power ground
vsw_ks_hs  = Net("VSW_KS_HS")   # HS Kelvin-source return (driver return point)
gnd_ks_ls  = Net("GND_KS_LS")   # LS Kelvin-source return (driver return point)

# ------------------------------------------------------------------
# Gate resistors (series gate limiting, per Gate Resistor Rule)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

# ------------------------------------------------------------------
# TOLL SiC MOSFETs (IMT65R033M2H, 12 pins)
#   1: G   2: KS   3-9: S   10-12: D
# ------------------------------------------------------------------
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # High-side
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # Low-side

# ---- High-side MOSFET ----
gate_h += r_gate_h[1]                      # gate drive input -> gate resistor
r_gate_h[2] += q1[1]                       # gate resistor -> HS gate
q1[2]       += vsw_ks_hs                   # Kelvin Source -> dedicated KS return net
q1[3,4,5,6,7,8,9] += vsw                   # Source pins -> VSW
q1[10,11,12]      += vbus_p                # Drain pins -> VBUS+

# ---- Low-side MOSFET ----
gate_l += r_gate_l[1]                      # gate drive input -> gate resistor
r_gate_l[2] += q2[1]                       # gate resistor -> LS gate
q2[2]       += gnd_ks_ls                   # Kelvin Source -> dedicated KS return net
q2[3,4,5,6,7,8,9] += gnd                   # Source pins -> GND
q2[10,11,12]      += vsw                   # Drain pins -> VSW

# ------------------------------------------------------------------
# VBUS decoupling: >= 8 caps for high dv/dt loop
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
