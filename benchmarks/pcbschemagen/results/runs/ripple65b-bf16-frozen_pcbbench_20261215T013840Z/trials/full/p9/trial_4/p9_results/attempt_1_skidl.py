from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus   = Net("VBUS+")     # 400V DC bus positive input
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input
vsw    = Net("VSW")       # Switch node output
gnd    = Net("GND")       # Power ground

# ------------------------------------------------------------------
# High-side SiC MOSFET (TO-247-4)
# IMZA65R015M2H pinout: 1=D, 2=S, 3=KS, 4=G
# ------------------------------------------------------------------
q1 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q1[1] += vbus    # Drain -> VBUS+
q1[2] += vsw     # Source -> switch node
q1[3] += vsw     # Kelvin Source -> switch node (low-inductance return)
q1[4] += gate_h  # Gate -> GATE_H

# ------------------------------------------------------------------
# Low-side SiC MOSFET (TO-247-4)
# ------------------------------------------------------------------
q2 = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q2[1] += vsw     # Drain -> switch node
q2[2] += gnd     # Source -> GND
q2[3] += gnd     # Kelvin Source -> GND
q2[4] += gate_l  # Gate -> GATE_L

# ------------------------------------------------------------------
# Gate series resistors (10 ohm, 0805)
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_gh = R_0805(value="10")
r_gl = R_0805(value="10")

gate_h += r_gh[1]
r_gh[2] += q1[4]

gate_l += r_gl[1]
r_gl[2] += q2[4]

# ------------------------------------------------------------------
# High dv/dt decoupling bank: 8 x 100nF across VBUS+ and GND
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
