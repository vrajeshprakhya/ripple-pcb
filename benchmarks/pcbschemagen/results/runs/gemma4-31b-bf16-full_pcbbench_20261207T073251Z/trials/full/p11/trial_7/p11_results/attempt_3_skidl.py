from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")
hs_kelvin = Net("HS_KELVIN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOSFET_TOLT = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
q_high = MOSFET_TOLT()
q_low = MOSFET_TOLT()

# High-side MOSFET Connections
# Sources (1-6)
q_high[1] += vsw
q_high[2] += vsw
q_high[3] += vsw
q_high[4] += vsw
q_high[5] += vsw
q_high[6] += vsw
# Kelvin Source (7)
q_high[7] += hs_kelvin
# Gate (8) - connected via resistor below
# Drains (9-16)
q_high[9] += vbus_p
q_high[10] += vbus_p
q_high[11] += vbus_p
q_high[12] += vbus_p
q_high[13] += vbus_p
q_high[14] += vbus_p
q_high[15] += vbus_p
q_high[16] += vbus_p

# Low-side MOSFET Connections
# Sources (1-6)
q_low[1] += gnd
q_low[2] += gnd
q_low[3] += gnd
q_low[4] += gnd
q_low[5] += gnd
q_low[6] += gnd
# Kelvin Source (7)
q_low[7] += gnd
# Gate (8) - connected via resistor below
# Drains (9-16)
q_low[9] += vsw
q_low[10] += vsw
q_low[11] += vsw
q_low[12] += vsw
q_low[13] += vsw
q_low[14] += vsw
q_low[15] += vsw
q_low[16] += vsw

# Gate Resistors
rg_h = R_0805(value="4.7")
rg_l = R_0805(value="4.7")

# Connect High-side Gate: GATE_H -> rg_h -> q_high[8]
gate_h_in += rg_h[1]
rg_h[2] += q_high[8]

# Connect Low-side Gate: GATE_L -> rg_l -> q_low[8]
gate_l_in += rg_l[1]
rg_l[2] += q_low[8]

# High dv/dt Decoupling Capacitors (8 units)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
