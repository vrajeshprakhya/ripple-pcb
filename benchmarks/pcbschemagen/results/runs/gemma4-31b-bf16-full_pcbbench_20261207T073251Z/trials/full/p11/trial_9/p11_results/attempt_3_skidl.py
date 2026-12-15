from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# Instantiate MOSFETs using the required Part syntax
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-Side MOSFET Connections
# Drain pins (9-16)
for p in [9, 10, 11, 12, 13, 14, 15, 16]:
    q_high[p] += vbus_p
# Source pins (1-6)
for p in [1, 2, 3, 4, 5, 6]:
    q_high[p] += vsw
# Kelvin Source (7)
q_high[7] += vsw
# Gate (8) - connected via resistor later

# Low-Side MOSFET Connections
# Drain pins (9-16)
for p in [9, 10, 11, 12, 13, 14, 15, 16]:
    q_low[p] += vsw
# Source pins (1-6)
for p in [1, 2, 3, 4, 5, 6]:
    q_low[p] += gnd
# Kelvin Source (7)
q_low[7] += gnd
# Gate (8) - connected via resistor later

# Gate Drive Circuitry
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h_in += rg_h[1]
rg_h[2] += q_high[8]

gate_l_in += rg_l[1]
rg_l[2] += q_low[8]

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
