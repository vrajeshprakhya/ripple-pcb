from skidl import *

# ---- Nets ----
vbus   = Net("VBUS+")     # 400 V DC bus input
vsw    = Net("VSW")       # Switching-phase output
gnd    = Net("GND")       # Power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# ---- MOSFETs (TO-247-3: pin1=G, pin2=D, pin3=S) ----
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # High-side switch
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")  # Low-side switch

# High-side: Drain -> VBUS+, Source -> VSW, Gate -> GATE_H
q1[1] += gate_h
q1[2] += vbus
q1[3] += vsw

# Low-side: Drain -> VSW, Source -> GND, Gate -> GATE_L
q2[1] += gate_l
q2[2] += vsw
q2[3] += gnd

# ---- High-dv/dt decoupling bank: 8 x 100nF across VBUS+ and GND ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
