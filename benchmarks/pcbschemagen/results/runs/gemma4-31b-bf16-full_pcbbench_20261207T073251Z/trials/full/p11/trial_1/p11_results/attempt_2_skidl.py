from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
gnd_kelvin = Net("GND_KELVIN") # Dedicated return for low-side driver
vsw = Net("VSW")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-Side MOSFET
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
q_high[1, 2, 3, 4, 5, 6] += vsw                 # Sources to VSW
# High-side Kelvin Source is the return for the high-side driver (floating)
q_high[7] += Net("VS_HIGH") 

# Low-Side MOSFET
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drains to VSW
q_low[1, 2, 3, 4, 5, 6] += gnd                  # Power Sources to GND
# Kelvin Source connects to a dedicated driver return net to avoid Kelvin violation
q_low[7] += gnd_kelvin                          # KS to GND_KELVIN

# Gate Resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h_in += rg_h[1]
rg_h[2] += q_high[8]

gate_l_in += rg_l[1]
rg_l[2] += q_low[8]

# High dv/dt Decoupling Capacitors (8 units)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
