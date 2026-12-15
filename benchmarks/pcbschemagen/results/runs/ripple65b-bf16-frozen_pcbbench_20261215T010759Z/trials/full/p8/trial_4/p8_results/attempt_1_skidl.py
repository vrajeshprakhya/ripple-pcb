from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vbus_p  = Net("VBUS+")     # 400 V DC bus input
vsw     = Net("VSW")       # Switching phase output
gate_h  = Net("GATE_H")    # High-side gate drive input
gate_l  = Net("GATE_L")    # Low-side gate drive input
gnd     = Net("GND")       # Power ground

# ---------------------------------------------------------------
# Power MOSFETs (TO-247-3, 650 V SiC)
#   Pin 1 = Gate, Pin 2 = Drain, Pin 3 = Source
# ---------------------------------------------------------------
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # High-side
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # Low-side

# High-side: VBUS+ -> Drain, Source -> VSW, Gate -> GATE_H
q1[1] += gate_h
q1[2] += vbus_p
q1[3] += vsw

# Low-side: VSW -> Drain, Source -> GND, Gate -> GATE_L
q2[1] += gate_l
q2[2] += vsw
q2[3] += gnd

# ---------------------------------------------------------------
# VBUS high dv/dt decoupling: >= 8 caps across VBUS+ / GND
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
