from skidl import *

# Define Power Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")

# Define Gate Drive Signal Nets
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd_h_drv = Net("GND_H_DRV") # Dedicated Kelvin return for High Side
gnd_l_drv = Net("GND_L_DRV") # Dedicated Kelvin return for Low Side

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# MOSFETs
# Pins: 1:D, 2:S, 3:KS, 4:G
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side connections
q_high[1] += vbus_p      # Drain to VBUS+
q_high[2] += vsw         # Source to VSW (Power path)
q_high[3] += gnd_h_drv    # Kelvin Source to Driver Return (Signal path)

# Low-side connections
q_low[1] += vsw          # Drain to VSW (Power path)
q_low[2] += gnd           # Source to GND (Power path)
q_low[3] += gnd_l_drv     # Kelvin Source to Driver Return (Signal path)

# Gate Resistors
rg_h = R_0805(value="4.7")
rg_l = R_0805(value="4.7")

gate_h += rg_h[1]
rg_h[2] += q_high[4]

gate_l += rg_l[1]
rg_l[2] += q_low[4]

# Decoupling Capacitors for high dv/dt loop (8 units)
# Connected across the main power rails
for i in range(8):
    c_dec = C_film(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
