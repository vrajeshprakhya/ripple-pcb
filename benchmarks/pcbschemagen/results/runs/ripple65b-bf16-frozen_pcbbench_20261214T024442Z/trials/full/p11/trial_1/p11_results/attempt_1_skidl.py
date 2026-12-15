from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400 V bus input
vsw    = Net("VSW")       # Switching node (output)
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ============================================================
# High-side TOLT SiC MOSFET  (IMLT65R015M2H)
#   Pins 1-6 : Source
#   Pin  7   : Kelvin Source
#   Pin  8   : Gate
#   Pins 9-16: Drain
# ============================================================
q_hs = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_hs[1, 2, 3, 4, 5, 6] += vsw        # Source pins -> switching node
q_hs[7]                 += vsw        # Kelvin source -> switching node
q_hs[8]                 += gate_h     # Gate -> GATE_H
q_hs[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drain pins -> VBUS+

# ============================================================
# Low-side TOLT SiC MOSFET  (IMLT65R015M2H)
# ============================================================
q_ls = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_ls[1, 2, 3, 4, 5, 6] += gnd         # Source pins -> GND
q_ls[7]                 += gnd         # Kelvin source -> GND
q_ls[8]                 += gate_l     # Gate -> GATE_L
q_ls[9, 10, 11, 12, 13, 14, 15, 16] += vsw  # Drain pins -> switching node

# ============================================================
# Gate resistors (series gate termination)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q_hs[8]

gate_l += r_gl[1]
r_gl[2] += q_ls[8]

# ============================================================
# VBUS decoupling: >= 8 x 100 nF for high dv/dt loop
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
