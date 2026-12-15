from skidl import *

# Define Nets
vbus_plus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# MOSFETs
# Pins: 1:D, 2:S, 3:KS, 4:G
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-Side MOSFET Connections
qh[1] += vbus_plus  # Drain to VBUS+
qh[2] += vsw       # Source to VSW
qh[3] += vsw       # Kelvin Source to VSW (Driver return reference)

# Low-Side MOSFET Connections
ql[1] += vsw       # Drain to VSW
ql[2] += gnd       # Source to GND
ql[3] += gnd       # Kelvin Source to GND (Driver return reference)

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h += rg_h[1]
rg_h[2] += qh[4]

gate_l += rg_l[1]
rg_l[2] += ql[4]

# High dv/dt Loop Decoupling (8 capacitors)
# These capacitors are placed across the DC link (VBUS+ to GND)
for i in range(8):
    c_dec = C_0805(value="1uF")
    c_dec[1] += vbus_plus
    c_dec[2] += gnd

ERC()
