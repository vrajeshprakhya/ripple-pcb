from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c_in = C_FILM()
l_filter = L_PWR()
c_out = C_FILM()
r_damp = R_0805(value="100k")

# Input Stage: C_in from VBUS_IN to PGND
vbus_in += c_in[1]
c_in[2] += pgnd

# Inductor Stage: VBUS_IN to VBUS_FILT
# Pins 1-6 are Terminal A, Pins 7-12 are Terminal B
vbus_in += l_filter[1, 2, 3, 4, 5, 6]
l_filter[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Stage: C_out from VBUS_FILT to PGND
vbus_filt += c_out[1]
c_out[2] += pgnd

# Damping Stage: R_damp in parallel with C_out
vbus_filt += r_damp[1]
r_damp[2] += pgnd

ERC()
