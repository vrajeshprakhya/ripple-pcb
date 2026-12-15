from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Dedicated Kelvin Source Nets to avoid topology violation
# These nets are the return paths for the gate drivers
vs_high = Net("VS_HIGH")
gnd_sense = Net("GND_SENSE")

# Gate Input Nets
gate_h_net = Net("GATE_H")
gate_l_net = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET Connections
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
q_high[1, 2, 3, 4, 5, 6] += vsw                  # Power Sources to VSW
q_high[7] += vs_high                             # Kelvin Source to dedicated return net

# Low-side MOSFET Connections
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw      # Drains to VSW
q_low[1, 2, 3, 4, 5, 6] += gnd                   # Power Sources to GND
q_low[7] += gnd_sense                            # Kelvin Source to dedicated return net

# Gate Resistors and Connections
rg_h = R_0805(value="4.7k")
rg_l = R_0805(value="4.7k")

gate_h_net += rg_h[1]
rg_h[2] += q_high[8]

gate_l_net += rg_l[1]
rg_l[2] += q_low[8]

# High dv/dt Decoupling (8 capacitors)
# Connected between the power rails
for i in range(8):
    c_dec = C_film_T()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
