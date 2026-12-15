from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
pgnd = Net("PGND")  # Power Ground for high current
sgnd = Net("SGND")  # Signal Ground for driver returns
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
# qh[3] is the Kelvin Source for the high-side driver (handled externally)

# Low-Side Connections
ql[1] += vsw        # Drain -> VSW
ql[2] += pgnd        # Source -> PGND (Power path)
ql[4] += gate_l     # Gate -> GATE_L
ql[3] += sgnd        # Kelvin Source -> SGND (Driver return path)

# High dv/dt Decoupling Bank (8 capacitors)
# Placed between the high voltage rail and the power ground
for i in range(8):
    c_dec = C_0805(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += pgnd

ERC()
