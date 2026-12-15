from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Kelvin Source Nets (MUST be separate from power source nets)
ks_h = Net("KS_H")
ks_l = Net("KS_L")

# Define Gate Input Nets
gate_h_in = Net("GATE_H")
gate_l_in = Net("GATE_L")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs (TO-247-4)
# Pins: 1:D(Drain), 2:S(Source), 3:KS(Kelvin Source), 4:G(Gate)
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side connections
q_high[1] += vbus_p    # Drain to VBUS+
q_high[2] += vsw       # Source to VSW (Power Path)
q_high[3] += ks_h      # Kelvin Source to separate net KS_H (Signal Path)

# Low-side connections
q_low[1] += vsw       # Drain to VSW (Power Path)
q_low[2] += gnd        # Source to GND (Power Path)
q_low[3] += ks_l      # Kelvin Source to separate net KS_L (Signal Path)

# Gate Drive Circuitry
rg_h = R_0805(value="10")
rg_l = R_0805(value="10")

# High side gate path
gate_h_in += rg_h[1]
rg_h[2] += q_high[4]

# Low side gate path
gate_l_in += rg_l[1]
rg_l[2] += q_low[4]

# High dv/dt Decoupling (8 capacitors)
# These are placed across the main DC bus power loop
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
