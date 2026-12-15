from skidl import *

# Nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# High-side MOSFET (TOLL 650V SiC)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Gate resistor for high-side
r_gh = Part("test", "R", value="1k", footprint="test:R_0805")
gate_h += r_gh[1]
r_gh[2] += q1[8]
# Source pins to VSW
q1[1,2,3,4,5,6] += vsw
# Kelvin source to VSW
q1[7] += vsw
# Drain pins to VBUS+
q1[9,10,11,12,13,14,15,16] += vbus

# Low-side MOSFET (TOLL 650V SiC)
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Gate resistor for low-side
r_gl = Part("test", "R", value="1k", footprint="test:R_0805")
gate_l += r_gl[1]
r_gl[2] += q2[8]
# Source pins to GND
q2[1,2,3,4,5,6] += gnd
# Kelvin source to GND
q2[7] += gnd
# Drain pins to VSW
q2[9,10,11,12,13,14,15,16] += vsw

# Decoupling capacitors: 8x 100nF on VBUS+ to GND
for i in range(8):
    c = Part("test", "C", value="100nF", footprint="test:C_0805")
    c[1] += vbus
    c[2] += gnd

ERC()
