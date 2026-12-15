from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus_plus = Net("VBUS+")     # 400 V DC bus input
gate_h    = Net("GATE_H")    # High-side gate drive input
gate_l    = Net("GATE_L")    # Low-side gate drive input
vsw       = Net("VSW")       # Switching phase output (0 V .. 400 V)
gnd       = Net("GND")       # Power ground

# ------------------------------------------------------------------
# High-side MOSFET: VBUS+ -> Drain, Source -> VSW, Gate <- GATE_H
# ------------------------------------------------------------------
q1 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q1[2] += vbus_plus   # Drain
q1[3] += vsw         # Source
q1[1] += gate_h      # Gate

# ------------------------------------------------------------------
# Low-side MOSFET: VSW -> Drain, Source -> GND, Gate <- GATE_L
# ------------------------------------------------------------------
q2 = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q2[2] += vsw         # Drain
q2[3] += gnd         # Source
q2[1] += gate_l      # Gate

# ------------------------------------------------------------------
# 8x 100 nF decoupling capacitors across VBUS+/GND
# (high dv/dt commutation loop)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_plus
    c[2] += gnd

ERC()
