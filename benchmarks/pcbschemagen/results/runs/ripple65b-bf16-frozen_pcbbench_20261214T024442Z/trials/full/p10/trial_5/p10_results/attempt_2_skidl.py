from skidl import *

# ------------------------------------------------------------------
# Nets
# ------------------------------------------------------------------
vbus   = Net("VBUS+")
vsw    = Net("VSW")
gnd    = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks1    = Net("KS1")   # Kelvin source return for high-side driver
ks2    = Net("KS2")   # Kelvin source return for low-side driver

# ------------------------------------------------------------------
# Templates
# ------------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ------------------------------------------------------------------
# High-side MOSFET (TOLL 650V SiC) - drain to VBUS+, source to VSW
# ------------------------------------------------------------------
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VBUS+
q1[9,10,11,12,13,14,15,16] += vbus
# Source pins 1-6 -> VSW (power source)
q1[1,2,3,4,5,6] += vsw
# Kelvin source pin 7 -> dedicated KS1 net (driver return)
q1[7] += ks1
# Gate pin 8 -> gate resistor
q1[8] += gate_h

# ------------------------------------------------------------------
# Low-side MOSFET (TOLL 650V SiC) - drain to VSW, source to GND
# ------------------------------------------------------------------
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
# Drain pins 9-16 -> VSW
q2[9,10,11,12,13,14,15,16] += vsw
# Source pins 1-6 -> GND (power source)
q2[1,2,3,4,5,6] += gnd
# Kelvin source pin 7 -> dedicated KS2 net (driver return)
q2[7] += ks2
# Gate pin 8 -> gate resistor
q2[8] += gate_l

# ------------------------------------------------------------------
# Gate resistors (series with each MOSFET gate)
# ------------------------------------------------------------------
rg1 = R_0805(value="10")
rg2 = R_0805(value="10")
gate_h += rg1[1]
rg1[2] += q1[8]
gate_l += rg2[1]
rg2[2] += q2[8]

# ------------------------------------------------------------------
# VBUS decoupling: >= 8 caps for high dv/dt commutation loop
# ------------------------------------------------------------------
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += gnd

ERC()
