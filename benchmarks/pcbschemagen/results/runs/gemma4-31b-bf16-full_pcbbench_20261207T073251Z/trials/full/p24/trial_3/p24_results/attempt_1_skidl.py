from skidl import *

# Define Nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Component Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate Components
# Input Capacitor
c_in = C_FILM()
# Series Power Inductor
l_filter = L_PWR()
# Output Capacitor
c_out = C_FILM()
# Damping Resistor to prevent resonance
r_damp = R_0805(value="100k")

# Connections
# Input Stage: VBUS_IN -> C_in -> PGND
vbus_in += c_in[1]
c_in[2] += pgnd

# Filter Stage: VBUS_IN -> L_filter -> VBUS_FILT
# Inductor_power: pins 1-6 are Terminal A, pins 7-12 are Terminal B
l_filter[1, 2, 3, 4, 5, 6] += vbus_in
l_filter[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Stage: VBUS_FILT -> C_out/R_damp -> PGND
vbus_filt += c_out[1]
c_out[2] += pgnd

vbus_filt += r_damp[1]
r_damp[2] += pgnd

ERC()
