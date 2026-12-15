from skidl import *

# ============================================================
# Nets
# ============================================================
vbus       = Net("VBUS+")
gate_h     = Net("GATE_H")
gate_l     = Net("GATE_L")
vsw        = Net("VSW")
gnd        = Net("GND")
ks_hs      = Net("KS_HS")    # Kelvin source of high-side switch
ks_ls      = Net("KS_LS")    # Kelvin source of low-side switch

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series with MOSFET gates)
# ============================================================
r_gh = R_0805(value="4.7k")
r_gl = R_0805(value="4.7k")
gate_h += r_gh[1]
gate_l += r_gl[1]

# ============================================================
# High-side TOLL MOSFET (IMLT65R015M2H)
#   Pins 1-6 : Source
#   Pin  7   : Kelvin Source (KS)  -> dedicated KS net
#   Pin  8   : Gate
#   Pins 9-16: Drain
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[1, 2, 3, 4, 5, 6] += vsw                 # Source pins -> VSW
q1[7]                 += ks_hs               # Kelvin Source -> dedicated KS net
q1[8]                 += r_gh[2]             # Gate <- gate resistor
q1[9, 10, 11, 12, 13, 14, 15, 16] += vbus   # Drain pins -> VBUS+

# ============================================================
# Low-side TOLL MOSFET (IMLT65R015M2H)
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[1, 2, 3, 4, 5, 6] += gnd                 # Source pins -> GND
q2[7]                 += ks_ls               # Kelvin Source -> dedicated KS net
q2[8]                 += r_gl[2]             # Gate <- gate resistor
q2[9, 10, 11, 12, 13, 14, 15, 16] += vsw    # Drain pins -> VSW

# ============================================================
# VBUS decoupling: >=8 x 100nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
