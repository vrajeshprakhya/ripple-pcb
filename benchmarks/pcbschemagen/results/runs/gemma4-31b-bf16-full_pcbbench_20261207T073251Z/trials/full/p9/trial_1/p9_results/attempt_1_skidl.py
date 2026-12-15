from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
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

# High-Side Connections
qh[1] += vbus_p      # Drain -> VBUS+
qh[2] += vsw        # Source -> VSW
qh[4] += gate_h     # Gate -> GATE_H
# Kelvin Source for High Side is typically handled by the floating driver return
# Since driver is not provided, we leave KS as the reference for GATE_H

# Low-Side Connections
ql[1] += vsw        # Drain -> VSW
ql[2] += gnd        # Source -> GND
ql[4] += gate_l     # Gate -> GATE_L
ql[3] += gnd        # Kelvin Source -> GND (Driver return)

# High dv/dt Decoupling Bank (8 capacitors)
# Placed across VBUS+ and GND to stabilize the DC link
for i in range(8):
    c_dec = C_0805(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
