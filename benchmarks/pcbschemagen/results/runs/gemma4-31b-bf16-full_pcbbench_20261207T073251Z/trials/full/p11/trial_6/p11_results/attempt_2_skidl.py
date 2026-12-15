from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOSFET = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
qh = MOSFET() # High side
ql = MOSFET() # Low side

# Pin Groups for TOLL package
source_pins = [1, 2, 3, 4, 5, 6]
drain_pins = [9, 10, 11, 12, 13, 14, 15, 16]

# High-Side MOSFET Connections
for p in drain_pins:
    qh[p] += vbus_p
for p in source_pins:
    qh[p] += vsw
qh[7] += ks_h

# High-Side Gate Path
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]

# Low-Side MOSFET Connections
for p in drain_pins:
    ql[p] += vsw
for p in source_pins:
    ql[p] += gnd
ql[7] += gnd # Kelvin Source connected to GND for low side

# Low-Side Gate Path
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += ql[8]

# High dv/dt Decoupling: 8x C_film between VBUS+ and GND
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
