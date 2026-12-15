from skidl import *

# ============================================================
# Nets
# ============================================================
vbus    = Net("VBUS+")     # 400V input bus
vsw     = Net("VSW")       # Switching output node
gate_h  = Net("GATE_H")    # High-side gate drive input
gate_l  = Net("GATE_L")    # Low-side gate drive input
gnd     = Net("GND")       # Power ground

# Kelvin Source return nets (dedicated low-inductance driver return nodes)
vsw_ks  = Net("VSW_KS")    # High-side KS return (future high-side driver GND2/VS)
gnd_ks  = Net("GND_KS")    # Low-side KS return (future low-side driver GND2/VS)

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# High-side TOLT MOSFET (IMLT65R015M2H)
#   Pins 1-6 : Source (power)   -> VSW
#   Pin  7   : Kelvin Source    -> VSW_KS (separate driver return node)
#   Pin  8   : Gate             -> GATE_H (through series resistor)
#   Pins 9-16: Drain (tab)      -> VBUS+
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[1,2,3,4,5,6] += vsw                    # Source pins -> VSW
q1[7]           += vsw_ks                 # Kelvin Source -> dedicated VSW_KS net
q1[8]           += gate_h                 # Gate -> GATE_H
q1[9,10,11,12,13,14,15,16] += vbus        # Drain pins (tab) -> VBUS+

# ============================================================
# Low-side TOLT MOSFET (IMLT65R015M2H)
#   Pins 1-6 : Source (power)   -> GND
#   Pin  7   : Kelvin Source    -> GND_KS (separate driver return node)
#   Pin  8   : Gate             -> GATE_L (through series resistor)
#   Pins 9-16: Drain (tab)      -> VSW
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[1,2,3,4,5,6] += gnd                    # Source pins -> GND
q2[7]           += gnd_ks                 # Kelvin Source -> dedicated GND_KS net
q2[8]           += gate_l                 # Gate -> GATE_L
q2[9,10,11,12,13,14,15,16] += vsw         # Drain pins (tab) -> VSW

# ============================================================
# Gate resistors (10 ohm series, EMI / slew control)
# ============================================================
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[8]

gate_l += r_gl[1]
r_gl[2] += q2[8]

# ============================================================
# VBUS high dv/dt decoupling: 8x 100nF from VBUS+ to GND
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
