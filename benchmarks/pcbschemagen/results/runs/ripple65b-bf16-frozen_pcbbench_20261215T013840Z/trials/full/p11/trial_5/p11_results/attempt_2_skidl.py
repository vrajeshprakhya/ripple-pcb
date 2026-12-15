from skidl import *

# Nets
vbus    = Net("VBUS+")
vsw     = Net("VSW")
gnd     = Net("GND")
gate_h  = Net("GATE_H")
gate_l  = Net("GATE_L")

# Separate Kelvin Source nets (isolated from power Source pins)
ks_hs = Net("KS_HS")   # High-side Kelvin Source return (gate driver return path)
ks_ls = Net("KS_LS")   # Low-side Kelvin Source return (gate driver return path)

# High-side MOSFET (TOLT top-side-cooled SiC MOSFET)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[1,2,3,4,5,6]              += vsw     # Power Source pins -> VSW
q1[7]                        += ks_hs   # Kelvin Source -> dedicated KS net (NOT VSW)
q1[8]                        += gate_h  # Gate -> GATE_H
q1[9,10,11,12,13,14,15,16]   += vbus    # Drain pins (incl. tab) -> VBUS+

# Low-side MOSFET (TOLT top-side-cooled SiC MOSFET)
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[1,2,3,4,5,6]              += gnd     # Power Source pins -> GND
q2[7]                        += ks_ls    # Kelvin Source -> dedicated KS net (NOT GND)
q2[8]                        += gate_l   # Gate -> GATE_L
q2[9,10,11,12,13,14,15,16]   += vsw     # Drain pins (incl. tab) -> VSW

# Decoupling capacitors: 8x 100nF from VBUS+ to GND for high dv/dt loop
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
