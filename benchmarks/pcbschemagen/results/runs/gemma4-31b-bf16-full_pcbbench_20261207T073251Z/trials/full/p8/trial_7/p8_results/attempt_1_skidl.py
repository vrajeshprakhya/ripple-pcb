from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
ql = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-Side MOSFET Connections
qh[1] += R_0805(value="4.7")[2] # Gate
R_0805(value="4.7")[1] += gate_h # Gate resistor to input
qh[2] += vbus_p                 # Drain to VBUS+
qh[3] += vsw                    # Source to Switching Node

# Low-Side MOSFET Connections
ql[1] += R_0805(value="4.7")[2] # Gate
R_0805(value="4.7")[1] += gate_l # Gate resistor to input
ql[2] += vsw                    # Drain to Switching Node
ql[3] += gnd                    # Source to GND

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    cap = C_film(value="1uF")
    cap[1] += vbus_p
    cap[2] += gnd

ERC()
