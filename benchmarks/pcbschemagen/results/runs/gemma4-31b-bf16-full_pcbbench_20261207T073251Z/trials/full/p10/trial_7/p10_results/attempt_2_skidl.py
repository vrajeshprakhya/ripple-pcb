from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gnd_sense = Net("GND_SENSE") # Dedicated net for Low-side Kelvin Source
vs_high = Net("VS_HIGH")      # Dedicated net for High-side Kelvin Source
gate_h_net = Net("GATE_H")
gate_l_net = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")
q_low = Part("test", "IMT65R033M2H", footprint="test:IMT65R033M2H")

# High-side Connections
q_high[10, 11, 12] += vbus_p      # Drain pins to VBUS+
q_high[3, 4, 5, 6, 7, 8, 9] += vsw # Source pins to VSW
q_high[2] += vs_high              # Kelvin Source to dedicated return net

# Low-side Connections
q_low[10, 11, 12] += vsw          # Drain pins to VSW
q_low[3, 4, 5, 6, 7, 8, 9] += gnd  # Source pins to Power GND
q_low[2] += gnd_sense             # Kelvin Source to dedicated Sense GND

# Gate Resistors and Signals
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h_net += rg_h[1]
rg_h[2] += q_high[1]

gate_l_net += rg_l[1]
rg_l[2] += q_low[1]

# High dv/dt Decoupling (8 capacitors)
# Connected between the main power rail and power ground
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
