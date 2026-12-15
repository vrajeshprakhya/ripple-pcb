from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus   = Net("VBUS+")    # 400 V DC bus input
vsw    = Net("VSW")      # Switch node / output
gnd    = Net("GND")      # Power ground
gate_h = Net("GATE_H")   # High-side gate drive input
gate_l = Net("GATE_L")   # Low-side gate drive input

# ---------------------------------------------------------------
# High-side MOSFET (IMLT65R015M2H, TOLT top-side cooled)
#   Drain 9-16 -> VBUS+
#   Source 1-6 -> VSW
#   Kelvin Source 7 -> VSW (dedicated low-inductance driver return)
#   Gate 8 -> GATE_H
# ---------------------------------------------------------------
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[1,2,3,4,5,6] += vsw        # power source pins
qh[7]           += vsw        # Kelvin source -> same node as source
qh[8]           += gate_h     # gate
qh[9,10,11,12,13,14,15,16] += vbus   # drain pins

# ---------------------------------------------------------------
# Low-side MOSFET (IMLT65R015M2H, TOLT top-side cooled)
#   Drain 9-16 -> VSW
#   Source 1-6 -> GND
#   Kelvin Source 7 -> GND (dedicated low-inductance driver return)
#   Gate 8 -> GATE_L
# ---------------------------------------------------------------
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[1,2,3,4,5,6] += gnd        # power source pins
ql[7]           += gnd        # Kelvin source -> same node as source
ql[8]           += gate_l     # gate
ql[9,10,11,12,13,14,15,16] += vsw   # drain pins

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
