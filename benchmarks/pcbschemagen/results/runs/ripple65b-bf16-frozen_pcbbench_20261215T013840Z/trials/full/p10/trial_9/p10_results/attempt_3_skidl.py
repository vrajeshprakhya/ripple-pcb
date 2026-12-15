from skidl import *

# Define nets
vbus     = Net("VBUS+")
vbus_ks  = Net("VBUS_KS")
gnd      = Net("GND")
gnd_ks   = Net("GND_KS")
vsw      = Net("VSW")
gate_h   = Net("GATE_H")
gate_l   = Net("GATE_L")

# Templates for passives
R_0805  = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film  = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-side MOSFET (TOLL 650V SiC)
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
# Low-side MOSFET (TOLL 650V SiC)
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# Gate resistors
r_gate_h = R_0805(value="10")
r_gate_l = R_0805(value="10")

# Connect high-side MOSFET
q1[1] += r_gate_h[2]           # Gate -> gate resistor
q1[2] += vbus_ks               # Kelvin Source -> dedicated KS net (NOT power source net)
q1[3,4,5,6,7,8,9] += vbus      # Source pins -> VBUS+
q1[10,11,12] += vsw            # Drain pins -> VSW

# Connect low-side MOSFET
q2[1] += r_gate_l[2]           # Gate -> gate resistor
q2[2] += gnd_ks                # Kelvin Source -> dedicated KS net (NOT power source net)
q2[3,4,5,6,7,8,9] += gnd       # Source pins -> GND
q2[10,11,12] += vsw            # Drain pins -> VSW

# Connect gate inputs
r_gate_h[1] += gate_h
r_gate_l[1] += gate_l

# Decoupling capacitors: 8x 1uF 750V film caps from VBUS+ to GND
for i in range(8):
    c = C_film(value="1uF")
    c[1] += vbus
    c[2] += gnd

ERC()
