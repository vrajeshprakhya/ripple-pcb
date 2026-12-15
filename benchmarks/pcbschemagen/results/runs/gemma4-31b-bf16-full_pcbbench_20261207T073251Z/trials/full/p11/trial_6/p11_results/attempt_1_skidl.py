from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
# Kelvin source nets for driver returns
ks_h = Net("KS_H") 
ks_l = Net("KS_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOSFET = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
qh = MOSFET() # High side
ql = MOSFET() # Low side

# High-Side MOSFET Connections
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Sources to VSW
qh[7] += ks_h                                # Kelvin Source
# Gate resistor for QH
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]

# Low-Side MOSFET Connections
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drains to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                  # Sources to GND
ql[7] += ks_l                                # Kelvin Source
# Gate resistor for QL
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]

# Kelvin Source Return for Low Side
ks_l += gnd

# High dv/dt Decoupling: 8x C_film between VBUS+ and GND
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
