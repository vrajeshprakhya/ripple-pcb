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

# MOSFETs (TO-247-4)
# Pins: 1:D, 2:S, 3:KS, 4:G
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-Side Connections
q_high[1] += vbus_p    # Drain to VBUS+
q_high[2] += vsw       # Source to VSW
# q_high[3] is Kelvin Source (KS) - connected to driver return in full system

# Low-Side Connections
q_low[1] += vsw        # Drain to VSW
q_low[2] += gnd        # Source to GND
# q_low[3] is Kelvin Source (KS) - connected to driver return in full system

# Gate Drive Circuitry
rg_h = R_0805(value="4.7k")
rg_l = R_0805(value="4.7k")

gate_h += rg_h[1]
rg_h[2] += q_high[4]    # Gate High

gate_l += rg_l[1]
rg_l[2] += q_low[4]     # Gate Low

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
