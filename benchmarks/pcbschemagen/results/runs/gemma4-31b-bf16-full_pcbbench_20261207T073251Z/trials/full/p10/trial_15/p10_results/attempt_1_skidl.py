from skidl import *

# Define nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# High-Side MOSFET
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
qh[10, 11, 12] += vbus_p      # Drain to VBUS+
qh[3, 4, 5, 6, 7, 8, 9] += vsw # Source to VSW
qh[2] += vsw                  # Kelvin Source to VSW (Reference for High-Side)

# Low-Side MOSFET
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql[10, 11, 12] += vsw         # Drain to VSW
ql[3, 4, 5, 6, 7, 8, 9] += gnd # Source to GND
ql[2] += gnd                  # Kelvin Source to GND (Reference for Low-Side)

# Gate Resistors
rh = R_0805(value="4.7k")
rl = R_0805(value="4.7k")

gate_h += rh[1]
rh[2] += qh[1]

gate_l += rl[1]
rl[2] += ql[1]

# Decoupling Capacitors for high dv/dt loop (8 capacitors)
for i in range(8):
    c = C_0805(value="100nF")
    c[1] += vbus_p
    c[2] += gnd

ERC()
