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

# High-Side MOSFET
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                 # Sources to VSW
# Kelvin Source for High Side (Return path for High Side Driver)
# In a real circuit, this connects to the driver's VSS/COM
ks_h = Net("KS_H")
qh[7] += ks_h

# Low-Side MOSFET
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw    # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                 # Sources to GND
# Kelvin Source for Low Side (Return path for Low Side Driver)
ql[7] += gnd

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h += rg_h[1]
rg_h[2] += qh[8]

gate_l += rg_l[1]
rg_l[2] += ql[8]

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    cb = C_film()
    cb[1] += vbus_p
    cb[2] += gnd

ERC()
