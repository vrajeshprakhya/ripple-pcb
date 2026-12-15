from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_H") # Kelvin Source High
ks_l = Net("KS_L") # Kelvin Source Low

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
# Pins: 1:D, 2:S, 3:KS, 4:G
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side connections
q_high[1] += vbus_p    # Drain to VBUS+
q_high[2] += vsw       # Source to VSW
q_high[3] += ks_h      # Kelvin Source to separate return net
rg_h = R_0805(value="10")
gate_h += rg_h[1]
rg_h[2] += q_high[4]   # Gate resistor to Gate

# Low-side connections
q_low[1] += vsw        # Drain to VSW
q_low[2] += gnd        # Source to GND
q_low[3] += ks_l       # Kelvin Source to separate return net
rg_l = R_0805(value="10")
gate_l += rg_l[1]
rg_l[2] += q_low[4]    # Gate resistor to Gate

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
