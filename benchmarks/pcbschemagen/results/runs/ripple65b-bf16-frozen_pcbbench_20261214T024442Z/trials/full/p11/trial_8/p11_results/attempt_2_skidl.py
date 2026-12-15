from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# Dedicated Kelvin source nets (isolated from power source nets)
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors
r1 = R_0805(value="10")
r2 = R_0805(value="10")

# MOSFETs (TOLT top-side-cooled)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET connections
q1[9,10,11,12,13,14,15,16] += vbus_p   # Drain pins to VBUS+
q1[1,2,3,4,5,6] += vsw                  # Source pins to VSW
q1[7] += ks_h                           # Kelvin source to dedicated net
q1[8] += r1[2]                          # Gate through resistor

# Low-side MOSFET connections
q2[9,10,11,12,13,14,15,16] += vsw       # Drain pins to VSW
q2[1,2,3,4,5,6] += gnd                  # Source pins to GND
q2[7] += ks_l                           # Kelvin source to dedicated net
q2[8] += r2[2]                          # Gate through resistor

# Gate drive connections
gate_h += r1[1]
gate_l += r2[1]

# Decoupling capacitors (8 on VBUS+ to GND)
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
