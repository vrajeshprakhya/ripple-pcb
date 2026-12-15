from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Dedicated Kelvin Source Nets (Driver Returns)
# These must be separate from the power source nets to satisfy Kelvin rules
vsw_ks = Net("VSW_KS")
gnd_ks = Net("GND_KS")

# Define Gate Signal Nets
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# High-side MOSFET
qh = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
qh[1] += vbus_p    # Drain
qh[2] += vsw       # Source (Power Path)
qh[3] += vsw_ks    # Kelvin Source (Driver Return Path)
# Gate connection with series resistor
rg_h = R_0805(value="10")
gate_h_in += rg_h[1]
rg_h[2] += qh[4]    # Gate

# Low-side MOSFET
ql = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
ql[1] += vsw       # Drain
ql[2] += gnd       # Source (Power Path)
ql[3] += gnd_ks    # Kelvin Source (Driver Return Path)
# Gate connection with series resistor
rg_l = R_0805(value="10")
gate_l_in += rg_l[1]
rg_l[2] += ql[4]    # Gate

# High dv/dt Decoupling Loop (8 capacitors)
# These capacitors are placed across the main power rails to suppress ringing
for i in range(8):
    c_dec = C_film()
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
