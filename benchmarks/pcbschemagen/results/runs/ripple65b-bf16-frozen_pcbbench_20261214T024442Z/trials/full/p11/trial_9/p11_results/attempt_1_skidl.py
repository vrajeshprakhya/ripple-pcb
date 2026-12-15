from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate MOSFETs (TOLT SiC MOSFETs)
q1 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # High-side
q2 = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")  # Low-side

# Connect high-side MOSFET
q1[9,10,11,12,13,14,15,16] += vbus_p   # Drain pins to VBUS+
q1[1,2,3,4,5,6] += vsw                  # Source pins to VSW
q1[7] += vsw                            # Kelvin source to VSW
# Gate pin 8 connected via resistor below

# Connect low-side MOSFET
q2[9,10,11,12,13,14,15,16] += vsw       # Drain pins to VSW
q2[1,2,3,4,5,6] += gnd                  # Source pins to GND
q2[7] += gnd                            # Kelvin source to GND
# Gate pin 8 connected via resistor below

# Gate resistors
r_gate_h = R_0805(value="10k")
r_gate_l = R_0805(value="10k")
gate_h += r_gate_h[1]
r_gate_h[2] += q1[8]
gate_l += r_gate_l[1]
r_gate_l[2] += q2[8]

# Decoupling capacitors on VBUS+ to GND (8 caps)
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
