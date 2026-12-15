from skidl import *

# ============================================================
# Nets
# ============================================================
vbus   = Net("VBUS+")     # 400 V DC bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Power ground

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series between gate drive and MOSFET gate)
# ============================================================
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

# ============================================================
# High-side MOSFET (TOLT top-side cooled SiC MOSFET)
#   Pins 1-6 : Source (power)
#   Pin  7   : Kelvin Source (KS)
#   Pin  8   : Gate
#   Pins 9-16: Drain (tab)
# ============================================================
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Source (power) -> VSW
q_hs[1,2,3,4,5,6] += vsw
# Kelvin Source -> VSW (Kelvin source tied to switch node)
q_hs[7] += vsw
# Gate -> series gate resistor
q_hs[8] += r_gate_h[2]
# Drain -> VBUS+
q_hs[9,10,11,12,13,14,15,16] += vbus

# ============================================================
# Low-side MOSFET (TOLT top-side cooled SiC MOSFET)
# ============================================================
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Source (power) -> GND
q_ls[1,2,3,4,5,6] += gnd
# Kelvin Source -> GND (Kelvin source tied to source potential)
q_ls[7] += gnd
# Gate -> series gate resistor
q_ls[8] += r_gate_l[2]
# Drain -> VSW
q_ls[9,10,11,12,13,14,15,16] += vsw

# ============================================================
# Gate drive inputs
# ============================================================
gate_h += r_gate_h[1]
gate_l += r_gate_l[1]

# ============================================================
# VBUS decoupling: >=8 x 100 nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
