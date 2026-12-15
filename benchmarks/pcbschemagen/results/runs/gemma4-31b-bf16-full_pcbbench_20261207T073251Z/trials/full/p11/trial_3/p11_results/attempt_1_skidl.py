from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
q_low = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET Connections
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drain to VBUS+
q_high[1, 2, 3, 4, 5, 6] += vsw                 # Source to VSW
q_high[8] += gate_h                             # Gate
q_high[7] += Net("VS_HIGH")                     # Kelvin Source for high-side driver return

# Low-side MOSFET Connections
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drain to VSW
q_low[1, 2, 3, 4, 5, 6] += gnd                  # Source to GND
q_low[8] += gate_l                             # Gate
q_low[7] += gnd                                 # Kelvin Source to GND

# Decoupling Capacitors (8 units for high dv/dt loop)
for i in range(8):
    c = C_film()
    c[1] += vbus_p
    c[2] += gnd

ERC()
