from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Sources to VSW
qh[8] += gate_h                              # Gate
qh[7] += vsw                                 # Kelvin Source to VSW (Return for High-side)

# Low-Side MOSFET
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                  # Sources to GND
ql[8] += gate_l                              # Gate
ql[7] += gnd                                 # Kelvin Source to GND (Return for Low-side)

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
