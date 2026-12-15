from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET Connections
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p  # Drain to VBUS+
qh[1, 2, 3, 4, 5, 6] += vsw                  # Source to VSW
qh[8] += gate_h                             # Gate
qh[7] += Net("VS_H")                         # Kelvin Source (Reference for High-side driver)

# Low-side MOSFET Connections
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw     # Drain to VSW
ql[1, 2, 3, 4, 5, 6] += gnd                   # Source to GND
ql[8] += gate_l                             # Gate
ql[7] += gnd                                 # Kelvin Source to GND

# High dv/dt Decoupling: 8 Film Capacitors
for i in range(8):
    cap = C_film()
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
