from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus   = Net("VBUS+")    # 400 V DC bus input
vsw    = Net("VSW")      # Switch node / output
gnd    = Net("GND")      # Power ground
gate_h = Net("GATE_H")   # High-side gate drive input
gate_l = Net("GATE_L")   # Low-side gate drive input

# Dedicated driver-return nets for the Kelvin Source pins.
# These are the nets a gate driver's GND2/VS pin would tie to.
gnd2_h = Net("GND2_H")   # High-side driver return (Kelvin Source)
gnd2_l = Net("GND2_L")   # Low-side driver return (Kelvin Source)

# ---------------------------------------------------------------
# High-side MOSFET (IMLT65R015M2H, TOLT top-side cooled)
#   Drain 9-16     -> VBUS+
#   Source 1-6     -> VSW
#   Kelvin Source 7 -> GND2_H (separate driver-return net)
#   Gate 8         -> GATE_H
# ---------------------------------------------------------------
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[1,2,3,4,5,6] += vsw             # power source pins
qh[7]           += gnd2_h          # Kelvin source -> dedicated driver return net
qh[8]           += gate_h          # gate
qh[9,10,11,12,13,14,15,16] += vbus # drain pins

# ---------------------------------------------------------------
# Low-side MOSFET (IMLT65R015M2H, TOLT top-side cooled)
#   Drain 9-16     -> VSW
#   Source 1-6     -> GND
#   Kelvin Source 7 -> GND2_L (separate driver-return net)
#   Gate 8         -> GATE_L
# ---------------------------------------------------------------
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[1,2,3,4,5,6] += gnd             # power source pins
ql[7]           += gnd2_l          # Kelvin source -> dedicated driver return net
ql[8]           += gate_l          # gate
ql[9,10,11,12,13,14,15,16] += vsw # drain pins

# ---------------------------------------------------------------
# Small resistors tie the driver-return nets to GND so they are
# defined nodes even without a gate driver populated. In a real
# build these nets would connect to the driver's GND2/VS pin
# and its shunt resistor to GND.
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gnd2_h = R_0805(value="10k")
r_gnd2_l = R_0805(value="10k")

r_gnd2_h[1] += gnd2_h
r_gnd2_h[2] += gnd

r_gnd2_l[1] += gnd2_l
r_gnd2_l[2] += gnd

# ---------------------------------------------------------------
# Decoupling capacitors: 8 x 100 nF across VBUS+ and GND
# (high dv/dt DC-link loop decoupling)
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

for cap in (c1, c2, c3, c4, c5, c6, c7, c8):
    cap[1] += vbus
    cap[2] += gnd

ERC()
