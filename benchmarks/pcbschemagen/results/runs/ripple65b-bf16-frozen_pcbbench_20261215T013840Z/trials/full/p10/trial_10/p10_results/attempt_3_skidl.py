from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_p  = Net("VBUS+")      # 400 V DC bus (input)
vsw     = Net("VSW")        # Half-bridge switch node (output)
gate_h  = Net("GATE_H")     # High-side gate drive input
gate_l  = Net("GATE_L")     # Low-side gate drive input
gnd     = Net("GND")        # Power ground

# Kelvin-source return nets (separate from power source nets)
vsw_ks  = Net("VSW_KS")     # High-side Kelvin source (clean return)
gnd_ks  = Net("GND_KS")     # Low-side Kelvin source (clean return)

# ------------------------------------------------------------------
# Passive template
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# High-side SiC MOSFET: TOLL 650V 15mohm (IMLT65R015M2H)
#   Pins 1-6  : Source
#   Pin  7    : Kelvin Source
#   Pin  8    : Gate
#   Pins 9-16 : Drain (tab)
# ------------------------------------------------------------------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[1,2,3,4,5,6]           += vsw        # power Source pins -> VSW
q1[7]                     += vsw_ks     # Kelvin Source -> dedicated KS net
q1[8]                     += gate_h     # Gate -> GATE_H input
q1[9,10,11,12,13,14,15,16] += vbus_p    # all Drain pins -> VBUS+

# ------------------------------------------------------------------
# Low-side SiC MOSFET: TOLL 650V 33mohm (IMT65R033M2H)
#   Pin  1    : Gate
#   Pin  2    : Kelvin Source
#   Pins 3-9  : Source
#   Pins 10-12: Drain
# ------------------------------------------------------------------
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1]                     += gate_l     # Gate -> GATE_L input
q2[2]                     += gnd_ks     # Kelvin Source -> dedicated KS net
q2[3,4,5,6,7,8,9]         += gnd        # power Source pins -> GND
q2[10,11,12]              += vsw        # all Drain pins -> VSW

# ------------------------------------------------------------------
# 8x 100nF decoupling capacitors on VBUS+ for high dv/dt loop
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
