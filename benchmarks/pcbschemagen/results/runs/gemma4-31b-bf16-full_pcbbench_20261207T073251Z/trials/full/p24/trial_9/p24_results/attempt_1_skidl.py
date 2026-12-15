from skidl import *

# Define nets
vbus_in   = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd      = Net("PGND")

# Templates for passives
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c_in    = C_FILM()
l_power = Part("test", "Inductor_power", footprint="test:Inductor_power")
c_out   = C_FILM()
r_damp  = R_0805(value="100k")

# Input Capacitor (C1)
vbus_in += c_in[1]
c_in[2] += pgnd

# Power Inductor (L1)
# Pins 1-6 are Terminal A, Pins 7-12 are Terminal B
vbus_in += l_power[1, 2, 3, 4, 5, 6]
l_power[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Capacitor (C2)
vbus_filt += c_out[1]
c_out[2] += pgnd

# Damping Resistor (Rdamp) in parallel with C_out
vbus_filt += r_damp[1]
r_damp[2] += pgnd

ERC()
