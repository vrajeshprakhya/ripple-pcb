from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-Side MOSFET Connections
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Sources to VSW
# Gate path for QH
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]
# Kelvin Source for QH (Return path for high-side driver)
# Note: In a real circuit, qh[7] would connect to the high-side driver's VSS/COM

# Low-Side MOSFET Connections
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                  # Sources to GND
# Gate path for QL
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]
# Kelvin Source for QL
ql[7] += gnd

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    cap = C_film()
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
