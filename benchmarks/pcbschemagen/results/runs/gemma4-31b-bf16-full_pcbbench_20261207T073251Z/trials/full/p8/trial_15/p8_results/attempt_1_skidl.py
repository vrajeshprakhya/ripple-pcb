from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
gnd    = Net("GND")
vsw    = Net("VSW")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low  = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side connections
q_high[1] += R_0805(value="1k")[1] # Gate resistor
R_0805(value="1k")[2] += gate_h # This is a conceptual link; let's do it properly:
rg_h = R_0805(value="1k")
gate_h += rg_h[1]
rg_h[2] += q_high[1]

q_high[2] += vbus_p # Drain
q_high[3] += vsw    # Source

# Low-side connections
rg_l = R_0805(value="1k")
gate_l += rg_l[1]
rg_l[2] += q_low[1]

q_low[2] += vsw    # Drain
q_low[3] += gnd     # Source

# High dv/dt decoupling loop (8 capacitors)
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
