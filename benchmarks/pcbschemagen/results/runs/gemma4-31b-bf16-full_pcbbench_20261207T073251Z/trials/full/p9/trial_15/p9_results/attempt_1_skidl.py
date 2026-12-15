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
# Pins: 1:D, 2:S, 3:KS, 4:G
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side connections
q_high[1] += vbus_p      # Drain to VBUS+
q_high[2] += vsw         # Source to VSW
q_high[3] += Net("GND_H") # Kelvin Source to High-side Driver Return (GND_H)

# Low-side connections
q_low[1] += vsw          # Drain to VSW
q_low[2] += gnd           # Source to GND
q_low[3] += gnd           # Kelvin Source to GND

# Gate Resistors
rg_h = R_0805(value="4.7")
rg_l = R_0805(value="4.7")

gate_h += rg_h[1]
rg_h[2] += q_high[4]

gate_l += rg_l[1]
rg_l[2] += q_low[4]

# Decoupling Capacitors for high dv/dt loop (8 units)
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
