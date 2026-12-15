from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p = Net("VBUS+")     # 400V input bus (high-side drain)
gnd    = Net("GND")       # Power ground (low-side source)
vsw    = Net("VSW")       # 400V switching output
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw_ks = Net("VSW_KS")    # Kelvin source return of high-side MOSFET
gnd_ks = Net("GND_KS")    # Kelvin source return of low-side MOSFET

# ------------------------------------------------------------------
# TOLT SiC MOSFETs (IMLT65R015M2H)
#   Pins 1-6  : Source (power)
#   Pin  7    : Kelvin Source (KS) -> dedicated return net
#   Pin  8    : Gate
#   Pins 9-16 : Drain (tab)
# ------------------------------------------------------------------
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET: Drain -> VBUS+, Source -> VSW, KS -> VSW_KS, Gate -> GATE_H
qh[1, 2, 3, 4, 5, 6] += vsw                 # all Source pins to VSW
qh[7]                += vsw_ks              # Kelvin Source -> dedicated return net
qh[8]                += gate_h              # Gate drive input
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # all Drain pins to VBUS+

# Low-side MOSFET: Drain -> VSW, Source -> GND, KS -> GND_KS, Gate -> GATE_L
ql[1, 2, 3, 4, 5, 6] += gnd                 # all Source pins to GND
ql[7]                += gnd_ks              # Kelvin Source -> dedicated return net
ql[8]                += gate_l              # Gate drive input
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw   # all Drain pins to VSW

# ------------------------------------------------------------------
# High dv/dt decoupling: >= 8 caps from VBUS+ to GND
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
