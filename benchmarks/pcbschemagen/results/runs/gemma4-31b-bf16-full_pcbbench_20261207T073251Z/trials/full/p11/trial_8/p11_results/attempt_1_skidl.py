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
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drain to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Source to VSW
# Gate drive for High Side
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]
# Kelvin Source for High Side (Floating return for driver)
# qh[7] is the Kelvin Source pin

# Low-Side MOSFET Connections
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drain to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                  # Source to GND
# Gate drive for Low Side
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]
# Kelvin Source for Low Side connected to GND
ql[7] += gnd

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
