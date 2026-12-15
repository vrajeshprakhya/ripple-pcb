from skidl import *

# ---------------- Nets ----------------
vbus_p = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Dedicated Kelvin-source return nets (separate from power source pins)
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------- Gate resistors ----------------
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")

gate_h += r_gate_h[1]
r_gate_h[2] += Net("Q1_GATE")

gate_l += r_gate_l[1]
r_gate_l[2] += Net("Q2_GATE")

# ---------------- High-side MOSFET (TOLT, top-side cooled) ----------------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q1[1, 2, 3, 4, 5, 6] += vsw              # Power source pins
q1[7] += ks_h                            # Kelvin source pin (dedicated return)
q1[8] += Net("Q1_GATE")                  # Gate
q1[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drain pins

# ---------------- Low-side MOSFET (TOLT, top-side cooled) ----------------
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2[1, 2, 3, 4, 5, 6] += gnd              # Power source pins
q2[7] += ks_l                            # Kelvin source pin (dedicated return)
q2[8] += Net("Q2_GATE")                  # Gate
q2[9, 10, 11, 12, 13, 14, 15, 16] += vsw  # Drain pins

# ---------------- VBUS decoupling (8x 100nF) ----------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
