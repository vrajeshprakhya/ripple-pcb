from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")

# Templates
MOSFET = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H", TEMPLATE=True)
C_FILM = Part("test", "C_film", footprint="test:C_film", TEMPLATE=True)
R_0805 = Part("test", "R", footprint="test:R_0805", TEMPLATE=True)

# Instantiate MOSFETs
q_high = MOSFET()
q_low = MOSFET()

# High-Side Connections
q_high[1] += vbus_p    # Drain -> VBUS+
q_high[2] += vsw       # Source -> VSW
q_high[3] += Net("GND_H_KELVIN") # Kelvin Source (Return for High Side Driver)
q_high[4] += gate_h    # Gate -> GATE_H

# Low-Side Connections
q_low[1] += vsw        # Drain -> VSW
q_low[2] += gnd        # Source -> GND
q_low[3] += gnd        # Kelvin Source -> GND
q_low[4] += gate_l    # Gate -> GATE_L

# High dv/dt Decoupling Bank (8 capacitors)
for i in range(8):
    c_dec = C_FILM(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
