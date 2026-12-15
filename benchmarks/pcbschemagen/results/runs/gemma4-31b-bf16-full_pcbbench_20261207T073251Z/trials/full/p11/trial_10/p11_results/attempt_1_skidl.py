from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
hs_ks = Net("HS_KELVIN_SOURCE") # High-side Kelvin Source reference

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                # Sources to VSW
qh[8] += gate_h                            # Gate
qh[7] += hs_ks                             # Kelvin Source

# Low-Side MOSFET
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw    # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                # Sources to GND
ql[8] += gate_l                            # Gate
ql[7] += gnd                               # Kelvin Source to GND

# High dv/dt Loop Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_FILM()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
