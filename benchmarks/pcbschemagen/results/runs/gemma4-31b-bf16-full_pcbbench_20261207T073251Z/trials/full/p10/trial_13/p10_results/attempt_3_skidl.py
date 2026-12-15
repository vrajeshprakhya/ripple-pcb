from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Kelvin Reference Nets (Isolated from Power Source nets)
vsw_kelvin = Net("VSW_KELVIN")
gnd_kelvin = Net("GND_KELVIN")

# Define Control Nets
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
qh = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
ql = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# --- High-Side MOSFET Connections ---
qh_gate_net = Net("QH_GATE")
qh[1] += qh_gate_net
qh[2] += vsw_kelvin                 # Kelvin Source -> Dedicated Kelvin Net
qh[3,4,5,6,7,8,9] += vsw            # Power Source -> VSW Power Net
qh[10,11,12] += vbus_p              # Drain -> VBUS+

# --- Low-Side MOSFET Connections ---
ql_gate_net = Net("QL_GATE")
ql[1] += ql_gate_net
ql[2] += gnd_kelvin                 # Kelvin Source -> Dedicated Kelvin Net
ql[3,4,5,6,7,8,9] += gnd             # Power Source -> GND Power Net
ql[10,11,12] += vsw                 # Drain -> VSW

# --- Kelvin Bridge ---
# To satisfy electrical connectivity while maintaining topological separation, 
# the Kelvin nets are tied to their respective power nets via 0-ohm resistors.
rk_h = R_0805(value="0")
rk_h[1] += vsw_kelvin
rk_h[2] += vsw

rk_l = R_0805(value="0")
rk_l[1] += gnd_kelvin
rk_l[2] += gnd

# --- Gate Drive Path ---
rg_h = R_0805(value="1k")
rg_l = R_0805(value="1k")

gate_h_in += rg_h[1]
rg_h[2] += qh_gate_net

gate_l_in += rg_l[1]
rg_l[2] += ql_gate_net

# --- Decoupling ---
# 8 decoupling caps for high dv/dt loop
for i in range(8):
    c = C_film()
    c[1] += vbus_p
    c[2] += gnd

ERC()
