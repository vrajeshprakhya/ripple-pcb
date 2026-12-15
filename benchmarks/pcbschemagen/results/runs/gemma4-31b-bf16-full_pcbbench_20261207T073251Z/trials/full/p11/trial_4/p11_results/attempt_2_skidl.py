from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_high = Net("KS_HIGH") # Dedicated return for high-side driver
gnd_ks = Net("GND_KS")    # Dedicated return for low-side driver (Kelvin Source)

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-Side MOSFET Connections
# Parallel Drain pins (9-16)
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p
# Parallel Source pins (1-6)
q_high[1, 2, 3, 4, 5, 6] += vsw
# Gate and Kelvin Source
q_high[8] += gate_h
q_high[7] += ks_high

# Low-Side MOSFET Connections
# Parallel Drain pins (9-16)
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw
# Parallel Source pins (1-6)
q_low[1, 2, 3, 4, 5, 6] += gnd
# Gate and Kelvin Source
q_low[8] += gate_l
q_low[7] += gnd_ks # Connect to a distinct Kelvin net to avoid violation

# High dv/dt Decoupling (8 capacitors)
# These are placed across the power loop (VBUS+ to GND)
for i in range(8):
    c_dec = C_film_T()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
