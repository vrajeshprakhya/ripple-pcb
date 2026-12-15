from skidl import *

# ---------------- Nets ----------------
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin-source nets (driver-return path, isolated from power source)
q1_ks_net = Net("Q1_KS")
q2_ks_net = Net("Q2_KS")

# ---------------- MOSFETs ----------------
# High-side MOSFET: Drain -> VBUS+, Source -> VSW, Gate -> GATE_H, KS -> Q1_KS
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[9,10,11,12,13,14,15,16] += vbus    # Drain (tab) pins
q1[1,2,3,4,5,6]            += vsw     # Power Source pins
q1[7]                      += q1_ks_net # Kelvin Source (separate net)
q1[8]                      += gate_h  # Gate

# Low-side MOSFET: Drain -> VSW, Source -> GND, Gate -> GATE_L, KS -> Q2_KS
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[9,10,11,12,13,14,15,16] += vsw     # Drain (tab) pins
q2[1,2,3,4,5,6]            += gnd     # Power Source pins
q2[7]                      += q2_ks_net # Kelvin Source (separate net)
q2[8]                      += gate_l  # Gate

# ---------------- Decoupling capacitors (8x 100nF across VBUS+ / GND) ----------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF"); c1[1] += vbus; c1[2] += gnd
c2 = C_0805(value="100nF"); c2[1] += vbus; c2[2] += gnd
c3 = C_0805(value="100nF"); c3[1] += vbus; c3[2] += gnd
c4 = C_0805(value="100nF"); c4[1] += vbus; c4[2] += gnd
c5 = C_0805(value="100nF"); c5[1] += vbus; c5[2] += gnd
c6 = C_0805(value="100nF"); c6[1] += vbus; c6[2] += gnd
c7 = C_0805(value="100nF"); c7[1] += vbus; c7[2] += gnd
c8 = C_0805(value="100nF"); c8[1] += vbus; c8[2] += gnd

ERC()
