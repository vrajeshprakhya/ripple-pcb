from skidl import *

# Define Nets
vbus_p = Net("VBUS+")
vsw = Net("VSW")
gnd = Net("GND")
gate_h = Net("GATE_H")
gate_l = Net("GATE_L")
ks_h = Net("KS_HIGH") # Kelvin Source return for high side driver

# Templates
MOSFET = Part("test", "IMZA65R015M2H", footprint="test:IMZA65R015M2H", TEMPLATE=True)
C_FILM = Part("test", "C_film", footprint="test:C_film", TEMPLATE=True)
R_0805 = Part("test", "R", footprint="test:R_0805", TEMPLATE=True)

# Instantiate MOSFETs
q_high = MOSFET()
q_low = MOSFET()

# High-Side Connections
q_high[1] += vbus_p    # Drain
q_high[2] += vsw       # Source
q_high[3] += ks_h      # Kelvin Source
q_high[4] += Net("G_H_INT") # Internal Gate Net

# Low-Side Connections
q_low[1] += vsw        # Drain
q_low[2] += gnd        # Source
q_low[3] += gnd        # Kelvin Source (Rule: connect to GND for low side)
q_low[4] += Net("G_L_INT") # Internal Gate Net

# Gate Resistors to prevent ERC unconnected pins and dampen ringing
r_gh = R_0805(value="10")
gate_h += r_gh[1]
r_gh[2] += Net("G_H_INT")

r_gl = R_0805(value="10")
gate_l += r_gl[1]
r_gl[2] += Net("G_L_INT")

# High dv/dt Decoupling Bank (8 capacitors)
for i in range(8):
    c_dec = C_FILM(value="1uF")
    c_dec[1] += vbus_p
    c_dec[2] += gnd

ERC()
