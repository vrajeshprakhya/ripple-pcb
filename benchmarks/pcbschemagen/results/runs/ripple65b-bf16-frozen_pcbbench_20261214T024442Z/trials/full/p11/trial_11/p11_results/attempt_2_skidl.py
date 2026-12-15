from skidl import *

# ============================================================
# Nets
# ============================================================
vbus_p = Net("VBUS+")     # 400V DC bus input
vsw    = Net("VSW")       # Half-bridge switch node (output) - power source net
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
gnd    = Net("GND")       # Power ground

# Dedicated Kelvin Source nets (separate from power source nets)
vsw_ks = Net("VSW_KS")    # High-side Kelvin source return
gnd_ks = Net("GND_KS")    # Low-side Kelvin source return

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Gate resistors (series with gate drive)
# ============================================================
rgh = R_0805(value="10")
rgl = R_0805(value="10")

# ============================================================
# High-side MOSFET: TOLT top-side-cooled 650V SiC MOSFET
# ============================================================
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus_p   # Drain pins 9-16 -> VBUS+
q1[1,2,3,4,5,6]            += vsw       # Source pins 1-6 -> VSW
q1[7]                      += vsw_ks    # Kelvin Source pin 7 -> dedicated KS net
q1[8]                      += rgh[2]    # Gate pin 8 -> gate resistor

# ============================================================
# Low-side MOSFET: TOLT top-side-cooled 650V SiC MOSFET
# ============================================================
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw      # Drain pins 9-16 -> VSW
q2[1,2,3,4,5,6]            += gnd       # Source pins 1-6 -> GND
q2[7]                      += gnd_ks    # Kelvin Source pin 7 -> dedicated KS net
q2[8]                      += rgl[2]    # Gate pin 8 -> gate resistor

# ============================================================
# Gate drive inputs
# ============================================================
gate_h += rgh[1]
gate_l += rgl[1]

# ============================================================
# VBUS decoupling: 8x 100nF for high dv/dt loop
# ============================================================
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
