from skidl import *

# Define Nets
vbus = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")
ks_high = Net("KS_HIGH")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOS_T = Part("test", "IMLT65R015M2H", footprint="test:IMLT65R015M2H")

# Instantiate MOSFETs
q_high = MOS_T()
q_low = MOS_T()

# --- High-side MOSFET Connections ---
# Drain pins (9-16) to VBUS+
q_high[9] += vbus
q_high[10] += vbus
q_high[11] += vbus
q_high[12] += vbus
q_high[13] += vbus
q_high[14] += vbus
q_high[15] += vbus
q_high[16] += vbus

# Source pins (1-6) to VSW
q_high[1] += vsw
q_high[2] += vsw
q_high[3] += vsw
q_high[4] += vsw
q_high[5] += vsw
q_high[6] += vsw

# Kelvin Source (7)
q_high[7] += ks_high

# Gate (8) with resistor
rg_h = R_0805(value="10")
gate_h_in += rg_h[1]
rg_h[2] += q_high[8]

# --- Low-side MOSFET Connections ---
# Drain pins (9-16) to VSW
q_low[9] += vsw
q_low[10] += vsw
q_low[11] += vsw
q_low[12] += vsw
q_low[13] += vsw
q_low[14] += vsw
q_low[15] += vsw
q_low[16] += vsw

# Source pins (1-6) to GND
q_low[1] += gnd
q_low[2] += gnd
q_low[3] += gnd
q_low[4] += gnd
q_low[5] += gnd
q_low[6] += gnd

# Kelvin Source (7) to GND
q_low[7] += gnd

# Gate (8) with resistor
rg_l = R_0805(value="10")
gate_l_in += rg_l[1]
rg_l[2] += q_low[8]

# --- High dv/dt Decoupling ---
# 8 decoupling capacitors between VBUS+ and GND
for i in range(8):
    c_dec = C_film_T()
    c_dec[1] += vbus
    c_dec[2] += gnd

ERC()
