from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus    = Net("VBUS+")   # 400 V DC bus input
vsw     = Net("VSW")     # Switch node (power source of HS MOSFET)
gnd     = Net("GND")     # Power ground (power source of LS MOSFET)

gate_h  = Net("GATE_H")  # High-side gate drive input
gate_l  = Net("GATE_L")  # Low-side gate drive input

# Dedicated Kelvin-source nets (driver return / sense reference).
# These are kept ELECTRICALLY SEPARATE from the power source pins
# so the high-dv/dt gate-return path does not share the bulk current path.
vsw_ks  = Net("VSW_KS")  # Kelvin source of high-side switch (driver return ref)
gnd_ks  = Net("GND_KS")  # Kelvin source of low-side switch (driver return ref)

# ------------------------------------------------------------------
# MOSFETs (TOLT top-side-cooled SiC, 650 V, 15 mohm)
#   Pins 1-6  : Source (power)
#   Pin  7    : Kelvin Source (KS)  -> separate low-inductance net
#   Pin  8    : Gate
#   Pins 9-16 : Drain (tab)
# ------------------------------------------------------------------
u1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # High-side
u2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # Low-side

# ---- High-side switch: VBUS+ -> VSW ----
u1[9,10,11,12,13,14,15,16] += vbus    # All drain pins -> VBUS+
u1[1,2,3,4,5,6]             += vsw    # All power source pins -> VSW
u1[7]                       += vsw_ks  # Kelvin source -> dedicated VSW_KS net
u1[8]                       += gate_h  # Gate -> GATE_H

# ---- Low-side switch: VSW -> GND ----
u2[9,10,11,12,13,14,15,16] += vsw     # All drain pins -> VSW
u2[1,2,3,4,5,6]             += gnd    # All power source pins -> GND
u2[7]                       += gnd_ks  # Kelvin source -> dedicated GND_KS net
u2[8]                       += gate_l  # Gate -> GATE_L

# ------------------------------------------------------------------
# Decoupling capacitors (8 total, 100 nF each) for the high dv/dt loops
#   c1..c4 : VBUS+ <-> GND  (high-side commutation loop)
#   c5..c8 : VSW   <-> GND  (low-side commutation loop)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

# 4 caps across the DC bus
for c in (c1, c2, c3, c4):
    c[1] += vbus
    c[2] += gnd

# 4 caps across the switch node
for c in (c5, c6, c7, c8):
    c[1] += vsw
    c[2] += gnd

ERC()
