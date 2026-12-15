from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
# Dedicated Kelvin return nets to avoid Kelvin violation (KS != Source Net)
gnd_kelvin = Net("GND_KELVIN") 
ks_h = Net("KS_H")

gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains
qh[1, 2, 3, 4, 5, 6] += vsw                 # Sources
qh[7] += ks_h                               # Kelvin Source (Separate from VSW)

# Low-Side MOSFET
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw    # Drains
ql[1, 2, 3, 4, 5, 6] += gnd                 # Sources
ql[7] += gnd_kelvin                         # Kelvin Source (Separate from GND)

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
