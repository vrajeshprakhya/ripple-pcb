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

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-Side MOSFET Connections
# Pin 1: Gate, Pin 2: Kelvin Source, 3-9: Source, 10-12: Drain
qh_gate_net = Net("QH_GATE")
qh[1] += qh_gate_net
qh[2] += vsw                        # Kelvin Source to VSW
qh[3,4,5,6,7,8,9] += vsw            # Power Source to VSW
qh[10,11,12] += vbus_p              # Drain to VBUS+

# Low-Side MOSFET Connections
ql_gate_net = Net("QL_GATE")
ql[1] += ql_gate_net
ql[2] += gnd                        # Kelvin Source to GND
ql[3,4,5,6,7,8,9] += gnd            # Power Source to GND
ql[10,11,12] += vsw                 # Drain to VSW

# Gate Resistors
rg_h = R_0805(value="1k")
rg_l = R_0805(value="1k")

gate_h_in += rg_h[1]
rg_h[2] += qh_gate_net

gate_l_in += rg_l[1]
rg_l[2] += ql_gate_net

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c = C_film()
    c[1] += vbus_p
    c[2] += gnd

ERC()
