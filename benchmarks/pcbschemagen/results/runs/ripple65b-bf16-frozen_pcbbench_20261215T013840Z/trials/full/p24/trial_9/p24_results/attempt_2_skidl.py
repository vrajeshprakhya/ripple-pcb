from skidl import *

# Nets
vbus_in = Net("VBUS_IN")
pgnd = Net("PGND")
vbus_filt = Net("VBUS_FILT")

# Templates for multiple instances
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Input film capacitors (4x 1uF in parallel)
c1_1 = C_FILM(value="1uF")
c1_2 = C_FILM(value="1uF")
c1_3 = C_FILM(value="1uF")
c1_4 = C_FILM(value="1uF")

# Output film capacitors (4x 1uF in parallel)
c2_1 = C_FILM(value="1uF")
c2_2 = C_FILM(value="1uF")
c2_3 = C_FILM(value="1uF")
c2_4 = C_FILM(value="1uF")

# Power inductor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Damping resistor
r_damp = R_0805(value="47")

# Connections
# Input to C1 (positive terminals)
vbus_in += c1_1[1], c1_2[1], c1_3[1], c1_4[1]

# C1 negative terminals to ground
c1_1[2] += pgnd
c1_2[2] += pgnd
c1_3[2] += pgnd
c1_4[2] += pgnd

# Inductor from input to output (Terminal A pins 1-6, Terminal B pins 7-12)
vbus_in += l1[1, 2, 3, 4, 5, 6]
vbus_filt += l1[7, 8, 9, 10, 11, 12]

# Output to C2 (positive terminals)
vbus_filt += c2_1[1], c2_2[1], c2_3[1], c2_4[1]

# C2 negative terminals to ground
c2_1[2] += pgnd
c2_2[2] += pgnd
c2_3[2] += pgnd
c2_4[2] += pgnd

# Damping resistor across inductor (VBUS_IN to VBUS_FILT)
vbus_in += r_damp[1]
vbus_filt += r_damp[2]

ERC()
