from skidl import *

# Nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# Dedicated Kelvin Source return nets (separate from power source pins)
ks_q1 = Net("KS_Q1")   # High-side Kelvin source return
ks_q2 = Net("KS_Q2")   # Low-side Kelvin source return

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs (TOLL 650V SiC)
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # High-side
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")  # Low-side

# Gate resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")

# High-side MOSFET connections
q1[1] += r1[2]                     # Gate
q1[2] += ks_q1                     # Kelvin Source (dedicated return net)
q1[3,4,5,6,7,8,9] += vbus          # Power Source pins
q1[10,11,12] += vsw                # Drain pins

# Low-side MOSFET connections
q2[1] += r2[2]                     # Gate
q2[2] += ks_q2                     # Kelvin Source (dedicated return net)
q2[3,4,5,6,7,8,9] += gnd           # Power Source pins
q2[10,11,12] += vsw                # Drain pins

# Gate inputs
r1[1] += gate_h
r2[1] += gate_l

# Decoupling capacitors (8x 100nF) on VBUS+
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
