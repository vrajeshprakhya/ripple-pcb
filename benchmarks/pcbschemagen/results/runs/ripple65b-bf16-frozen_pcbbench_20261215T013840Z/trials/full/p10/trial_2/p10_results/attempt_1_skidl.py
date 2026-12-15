from skidl import *

# Nets
vbus = Net("VBUS+")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vsw = Net("VSW")
pgnd = Net("PGND")

# High-side MOSFET (TOLL package, Kelvin source)
q1 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q1[1] += gate_h          # Gate
q1[2] += vsw             # Kelvin Source
q1[3,4,5,6,7,8,9] += vsw # Source pins
q1[10,11,12] += vbus     # Drain pins

# Low-side MOSFET (TOLL package, Kelvin source)
q2 = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q2[1] += gate_l          # Gate
q2[2] += pgnd            # Kelvin Source
q2[3,4,5,6,7,8,9] += pgnd # Source pins
q2[10,11,12] += vsw      # Drain pins

# Decoupling capacitors on VBUS+ (8x 100nF)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus
    c[2] += pgnd

ERC()
