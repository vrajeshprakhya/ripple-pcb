from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
gnd_ks = Net("GND_KS") # Dedicated Kelvin Ground to avoid violation
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
vs_h = Net("VS_H")     # High-side driver return

# Templates
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")
ql = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# High-side MOSFET Connections
# Drain pins (9-16) to VBUS+
qh[9, 10, 11, 12, 13, 14, 15, 16] += vbus_p
# Source pins (1-6) to VSW
qh[1, 2, 3, 4, 5, 6] += vsw
# Gate pin to GATE_H
qh[8] += gate_h
# Kelvin Source pin (7) to high-side return net
qh[7] += vs_h

# Low-side MOSFET Connections
# Drain pins (9-16) to VSW
ql[9, 10, 11, 12, 13, 14, 15, 16] += vsw
# Source pins (1-6) to Power GND
ql[1, 2, 3, 4, 5, 6] += gnd
# Gate pin to GATE_L
ql[8] += gate_l
# Kelvin Source pin (7) to dedicated Kelvin Ground net
ql[7] += gnd_ks

# High dv/dt Decoupling: 8 Film Capacitors
for i in range(8):
    cap = C_film()
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
