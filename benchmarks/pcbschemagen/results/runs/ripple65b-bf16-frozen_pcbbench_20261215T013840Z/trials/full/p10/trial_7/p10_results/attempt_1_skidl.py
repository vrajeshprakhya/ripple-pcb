from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400V DC bus (input)
vsw    = Net("VSW")       # Switch node (output)
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# ------------------------------------------------------------------
# Gate resistors (series gate limiting, per Gate Resistor Rule)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

gate_h += r_gate_h[1]
r_gate_h[2] += None  # placeholder, connected below after MOSFETs

# ------------------------------------------------------------------
# TOLL SiC MOSFETs (IMT65R033M2H, 12 pins)
#   1: G   2: KS   3-9: S   10-12: D
# ------------------------------------------------------------------
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # High-side
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # Low-side

# ---- High-side MOSFET ----
r_gate_h[2] += q1[1]                       # gate resistor -> HS gate
q1[2]       += vsw                         # Kelvin Source -> VSW
q1[3,4,5,6,7,8,9] += vsw                   # Source pins -> VSW
q1[10,11,12]      += vbus_p                # Drain pins -> VBUS+

# ---- Low-side MOSFET ----
r_gate_l[2] += q2[1]                       # gate resistor -> LS gate
q2[2]       += gnd                         # Kelvin Source -> GND
q2[3,4,5,6,7,8,9] += gnd                   # Source pins -> GND
q2[10,11,12]      += vsw                   # Drain pins -> VSW

# ------------------------------------------------------------------
# Gate drive inputs
# ------------------------------------------------------------------
gate_h += r_gate_h[1]
gate_l += r_gate_l[1]

# ------------------------------------------------------------------
# VBUS decoupling: >= 8 caps for high dv/dt loop
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
