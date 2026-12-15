from skidl import *

# Define Nets
vbus = Net("VBUS+")
gnd = Net("GND")
vsw = Net("VSW")
gate_h_net = Net("GATE_H")
gate_l_net = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
q_high = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")
q_low = Part("test", "IMW65R015M2H", footprint="test:IMW65R015M2H")

# High-side connections
q_high[2] += vbus    # Drain to VBUS+
q_high[3] += vsw     # Source to VSW

# Low-side connections
q_low[2] += vsw      # Drain to VSW
q_low[3] += gnd      # Source to GND

# Gate resistors
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

gate_h_net += rg_h[1]
rg_h[2] += q_high[1]

gate_l_net += rg_l[1]
rg_l[2] += q_low[1]

# Decoupling capacitors for high dv/dt loop (8 capacitors total)
# 4x Film capacitors for bulk
for i in range(4):
    cf = C_film(value="1uF")
    cf[1] += vbus
    cf[2] += gnd

# 4x Ceramic capacitors for high frequency
for i in range(4):
    cc = C_0805(value="100nF")
    cc[1] += vbus
    cc[2] += gnd

ERC()
