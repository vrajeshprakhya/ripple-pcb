from skidl import *

# Define Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOS_T = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
q_high = MOS_T()
q_low = MOS_T()

# High-side MOSFET Connections
# Drain pins (9-16) to VBUS+
q_high[9, 10, 11, 12, 13, 14, 15, 16] += vbus
# Source pins (1-6) to VSW
q_high[1, 2, 3, 4, 5, 6] += vsw
# Kelvin Source (7) - Floating/Driver return (not connected to GND)
q_high[7] += Net("KS_HIGH") 
# Gate (8)
rg_h = R_0805(value="10")
gate_h_in += rg_h[1]
rg_h[2] += q_high[8]

# Low-side MOSFET Connections
# Drain pins (9-16) to VSW
q_low[9, 10, 11, 12, 13, 14, 15, 16] += vsw
# Source pins (1-6) to GND
q_low[1, 2, 3, 4, 5, 6] += gnd
# Kelvin Source (7) to GND (Kelvin Source Rule)
q_low[7] += gnd
# Gate (8)
rg_l = R_0805(value="10")
gate_l_in += rg_l[1]
rg_l[2] += q_low[8]

# High dv/dt Decoupling (8 capacitors)
for i in range(8):
    c_dec = C_film_T()
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
