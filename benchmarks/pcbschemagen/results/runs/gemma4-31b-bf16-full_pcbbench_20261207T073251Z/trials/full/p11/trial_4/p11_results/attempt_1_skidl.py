from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_high = Net("KS_HIGH") # Kelvin source for high side

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-Side MOSFET Connections
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drains to VBUS+
q_high[1, 2, 3, 4, 5, 6] += vsw                 # Sources to VSW
q_high[8] += gate_h                             # Gate to GATE_H
q_high[7] += ks_high                            # Kelvin Source

# Low-Side MOSFET Connections
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw      # Drains to VSW
q_low[1, 2, 3, 4, 5, 6] += gnd                   # Sources to GND
q_low[8] += gate_l                              # Gate to GATE_L
q_low[7] += gnd                                  # Kelvin Source to GND

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film_T()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
