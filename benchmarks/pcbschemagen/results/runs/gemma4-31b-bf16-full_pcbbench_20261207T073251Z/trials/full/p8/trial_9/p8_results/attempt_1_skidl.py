from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h_sig = Net("GATE_H")
gate_l_sig = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film_tpl = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
MOS_tpl = Part("test", "IMW65R015M2H", TEMPLATE, footprint="test:IMW65R015M2H")

# Instantiate MOSFETs
q_high = MOS_tpl()
q_low  = MOS_tpl()

# High-Side Connections
q_high[2] += vbus_p  # Drain to VBUS+
q_high[3] += vsw     # Source to VSW (Output)

# Low-Side Connections
q_low[2] += vsw      # Drain to VSW (Output)
q_low[3] += gnd      # Source to GND

# Gate Drive Circuitry
rg_h = R_0805(value="4.7")
rg_l = R_0805(value="4.7")

gate_h_sig += rg_h[1]
rg_h[2]     += q_high[1] # Gate of HS

gate_l_sig += rg_l[1]
rg_l[2]     += q_low[1]  # Gate of LS

# High dv/dt Decoupling Loop (8 capacitors)
for i in range(8):
    c_dec = C_film_tpl(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
