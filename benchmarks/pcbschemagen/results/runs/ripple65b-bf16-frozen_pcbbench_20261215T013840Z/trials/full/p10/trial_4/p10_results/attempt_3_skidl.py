from skidl import *

# Nets
vbus   = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
vsw_ks = Net("VSW_KS")   # Kelvin source net for high-side
gnd_ks = Net("GND_KS")   # Kelvin source net for low-side
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Gate resistors
r1 = R_0805(value="10k")  # High-side gate resistor
r2 = R_0805(value="10k")  # Low-side gate resistor

# MOSFETs (TOLL 650V SiC)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # High-side
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # Low-side

# High-side MOSFET connections
q1[1,2,3,4,5,6] += vsw              # Power source pins -> VSW
q1[7] += vsw_ks                     # Kelvin source on dedicated net
q1[8] += r1[2]                      # Gate via resistor
q1[9,10,11,12,13,14,15,16] += vbus  # Drain pins

# Low-side MOSFET connections
q2[1,2,3,4,5,6] += gnd              # Power source pins -> GND
q2[7] += gnd_ks                     # Kelvin source on dedicated net
q2[8] += r2[2]                      # Gate via resistor
q2[9,10,11,12,13,14,15,16] += vsw  # Drain pins

# Gate drive connections
gate_h += r1[1]
gate_l += r2[1]

# Decoupling capacitors (8x 100nF between VBUS+ and GND)
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
