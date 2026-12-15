from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM_TMP = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
# Input capacitor
c_in = C_FILM_TMP(value="1uF")
# Output capacitor
c_out = C_FILM_TMP(value="1uF")
# Damping resistor
r_damp = R_0805(value="100k")
# Power Inductor
l_filt = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Connections
# Input Stage
vbus_in += c_in[1]
c_in[2] += pgnd

# Inductor connections (Pins 1-6 are Terminal A, 7-12 are Terminal B)
vbus_in += l_filt[1, 2, 3, 4, 5, 6]
l_filt[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Stage
vbus_filt += c_out[1]
c_out[2] += pgnd

# Damping network
vbus_filt += r_damp[1]
r_damp[2] += pgnd

ERC()
