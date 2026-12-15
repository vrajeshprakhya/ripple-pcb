from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
pgnd = Net("PGND") # Power Ground

# Define Signal/Return Nets
sgnd = Net("SGND")    # Low-side Signal Ground (Driver Return)
sgnd_h = Net("SGND_H") # High-side Signal Ground (Driver Return)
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
qh[3] += sgnd_h     # Kelvin Source -> High-side driver return (Isolated from VSW)

# Low-Side Connections
ql[1] += vsw        # Drain -> VSW
ql[2] += pgnd       # Source -> PGND (Power Path)
ql[4] += gate_l     # Gate -> GATE_L
ql[3] += sgnd       # Kelvin Source -> SGND (Signal Path/Driver Return)

# High dv/dt Decoupling Bank (8 capacitors)
# Placed across the DC bus (VBUS+ to PGND)
for i in range(8):
    c_dec = C_0805(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += pgnd

# Star-point connection: Connect SGND to PGND at a single point
# This maintains the logic that they are the same potential while keeping 
# the nets distinct for Kelvin violation checks.
sgnd += pgnd

ERC()
