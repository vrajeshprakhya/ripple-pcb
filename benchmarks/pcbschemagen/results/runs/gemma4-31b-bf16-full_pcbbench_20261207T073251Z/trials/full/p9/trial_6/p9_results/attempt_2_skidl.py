from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
hs_ks = Net("HS_KS")

# Passives Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")

# Instantiate MOSFETs directly to ensure pin mapping
q_high = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")
q_low = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H")

# High-side MOSFET Connections
q_high[1] += vbus_p    # Drain
q_high[2] += vsw       # Source
q_high[3] += hs_ks     # Kelvin Source
q_high[4] += gate_h    # Gate

# Low-side MOSFET Connections
q_low[1] += vsw        # Drain
q_low[2] += gnd        # Source
q_low[3] += gnd        # Kelvin Source
q_low[4] += gate_l     # Gate

# Decoupling Capacitors for high dv/dt loop (8 units)
for i in range(8):
    c_dec = C_FILM(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

# Gate Pull-down Resistors (E24 values)
# High-side pull-down: Gate to Kelvin Source
rg_h = R_0805(value="10k")
rg_h[1] += q_high[4]
rg_h[2] += q_high[3]

# Low-side pull-down: Gate to Kelvin Source
rg_l = R_0805(value="10k")
rg_l[1] += q_low[4]
rg_l[2] += q_low[3]

ERC()
