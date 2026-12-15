from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
gnd_h_kelvin = Net("GND_H_KELVIN")

# Define Templates
# Note: TEMPLATE is a constant provided by skidl, not a keyword argument
MOSFET_T = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H", TEMPLATE=True)
C_FILM_T = Part("test", "C_film", footprint="test:C_film", TEMPLATE=True)
R_0805_T = Part("test", "R", footprint="test:R_0805", TEMPLATE=True)

# Instantiate MOSFETs
q_high = MOSFET_T()
q_low = MOSFET_T()

# High-Side Connections
q_high[1] += vbus_p         # Drain
q_high[2] += vsw            # Source
q_high[3] += gnd_h_kelvin   # Kelvin Source
# Gate resistor for High Side
rg_h = R_0805_T(value="10")
gate_h += rg_h[1]
rg_h[2] += q_high[4]        # Gate

# Low-Side Connections
q_low[1] += vsw             # Drain
q_low[2] += gnd             # Source
q_low[3] += gnd             # Kelvin Source
# Gate resistor for Low Side
rg_l = R_0805_T(value="10")
gate_l += rg_l[1]
rg_l[2] += q_low[4]         # Gate

# High dv/dt Decoupling Bank (8 capacitors)
for i in range(8):
    c_dec = C_FILM_T(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
