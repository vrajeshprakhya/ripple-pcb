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

# Explicit Pin Lists
source_pins = [1, 2, 3, 4, 5, 6]
drain_pins = [9, 10, 11, 12, 13, 14, 15, 16]

# High-Side MOSFET Connections
# Connect all Drain pins to VBUS+
for pin_num in drain_pins:
    qh[pin_num] += vbus_p

# Connect all Source pins to VSW
for pin_num in source_pins:
    qh[pin_num] += vsw

# Connect Kelvin Source
qh[7] += ks_h

# High-Side Gate Path
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += qh[8]

# Low-Side MOSFET Connections
# Connect all Drain pins to VSW
for pin_num in drain_pins:
    ql[pin_num] += vsw

# Connect all Source pins to GND
for pin_num in source_pins:
    ql[pin_num] += gnd

# Connect Kelvin Source to GND
ql[7] += gnd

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
