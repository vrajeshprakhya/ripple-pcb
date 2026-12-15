from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus   = Net("VBUS+")     # 400 V high-voltage bus
vsw    = Net("VSW")       # Switch node (output)
gnd    = Net("GND")       # Low-voltage / power ground
gate_h = Net("GATE_H")    # High-side gate drive input
gate_l = Net("GATE_L")    # Low-side gate drive input

# Kelvin-source return nets (separate from power source nets)
ks1 = Net("KS1")          # Q1 Kelvin source return (high-side driver return)
ks2 = Net("KS2")          # Q2 Kelvin source return (low-side driver return)

# ------------------------------------------------------------------
# Passive templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# Q1: High-side TOLL SiC MOSFET (IMT65R033M2H)
#   Drain (10,11,12) -> VBUS+
#   Source (3..9)    -> VSW   (power source net)
#   Kelvin Source(2) -> KS1   (separate low-inductance return net)
#   Gate (1)         -> GATE_H (through R1)
# ------------------------------------------------------------------
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] += gate_h                    # Gate
q1[2] += ks1                       # Kelvin Source (SEPARATE net)
q1[3,4,5,6,7,8,9] += vsw           # All power Source pins
q1[10,11,12] += vbus               # All Drain pins

# ------------------------------------------------------------------
# Q2: Low-side TOLL SiC MOSFET (IMT65R033M2H)
#   Drain (10,11,12) -> VSW
#   Source (3..9)    -> GND  (power source net)
#   Kelvin Source(2) -> KS2  (separate low-inductance return net)
#   Gate (1)         -> GATE_L (through R2)
# ------------------------------------------------------------------
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] += gate_l                    # Gate
q2[2] += ks2                       # Kelvin Source (SEPARATE net)
q2[3,4,5,6,7,8,9] += gnd           # All power Source pins
q2[10,11,12] += vsw                # All Drain pins

# ------------------------------------------------------------------
# Series gate resistors (gate driver output -> MOSFET gate)
# ------------------------------------------------------------------
r1 = R_0805(value="10k")
r1[1] += gate_h
r1[2] += q1[1]

r2 = R_0805(value="10k")
r2[1] += gate_l
r2[2] += q2[1]

# ------------------------------------------------------------------
# Gate-drive return paths: driver return goes to KS, not to power Source
# High-side gate drive return references the Q1 Kelvin source node.
# Low-side  gate drive return references the Q2 Kelvin source node.
# ------------------------------------------------------------------
ks1 += gate_h          # high-side gate-drive return path -> KS1
ks2 += gate_l          # low-side  gate-drive return path -> KS2

# ------------------------------------------------------------------
# High dv/dt decoupling: 8x 100 nF across VBUS+ and GND
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
