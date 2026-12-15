from skidl import *

# ------------------------------------------------------------------
# Input / Output nets
# ------------------------------------------------------------------
vbus   = Net("VBUS+")     # 400V DC bus input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Half-bridge switch node output
gnd    = Net("GND")       # Power ground reference

# Separate Kelvin-source return nets (must NOT share a net with the
# power source pins of the MOSFETs).
vsw_ks = Net("VSW_KS")    # High-side Kelvin source return
gnd_ks = Net("GND_KS")    # Low-side Kelvin source return

# ------------------------------------------------------------------
# High-side MOSFET (TOLT top-side-cooled SiC, IMLT65R015M2H)
#   Drain (9-16) -> VBUS+
#   Source (1-6) -> VSW
#   Kelvin Source (7) -> VSW_KS
#   Gate (8) -> GATE_H
# ------------------------------------------------------------------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus
q1[1,2,3,4,5,6]            += vsw
q1[7]                       += vsw_ks   # Kelvin source -> dedicated net
q1[8]                       += gate_h

# ------------------------------------------------------------------
# Low-side MOSFET (TOLT top-side-cooled SiC, IMLT65R015M2H)
#   Drain (9-16) -> VSW
#   Source (1-6) -> GND
#   Kelvin Source (7) -> GND_KS
#   Gate (8) -> GATE_L
# ------------------------------------------------------------------
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw
q2[1,2,3,4,5,6]            += gnd
q2[7]                       += gnd_ks   # Kelvin source -> dedicated net
q2[8]                       += gate_l

# ------------------------------------------------------------------
# High dv/dt decoupling network: >=8 x 100nF between VBUS+ and GND
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
