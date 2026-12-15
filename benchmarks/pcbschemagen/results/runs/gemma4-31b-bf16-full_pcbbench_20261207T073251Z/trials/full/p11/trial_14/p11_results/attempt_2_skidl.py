from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")

# Define Gate and Kelvin Return Nets
gate_h = Net("GATE_H")
ks_h = Net("KS_H") # Dedicated Kelvin Source net for High-Side
gate_l = Net("GATE_L")
ks_l = Net("KS_L") # Dedicated Kelvin Source net for Low-Side

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Power Sources to VSW
qh[8] += gate_h                              # Gate
qh[7] += ks_h                                # Kelvin Source to dedicated net KS_H

# Low-Side MOSFET
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                  # Power Sources to GND
ql[8] += gate_l                              # Gate
ql[7] += ks_l                                # Kelvin Source to dedicated net KS_L

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
