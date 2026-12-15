from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR_T = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Components
c_in = C_FILM_T()
l_filter = L_PWR_T()
c_out = C_FILM_T()
r_damp = R_0805(value="100k")

# Input stage: C_in from VBUS_IN to PGND
c_in[1] += vbus_in
c_in[2] += pgnd

# Filter stage: Inductor from VBUS_IN to VBUS_FILT
# Pins 1-6 are Terminal A, Pins 7-12 are Terminal B
l_filter[1, 2, 3, 4, 5, 6] += vbus_in
l_filter[7, 8, 9, 10, 11, 12] += vbus_filt

# Output stage: C_out from VBUS_FILT to PGND
c_out[1] += vbus_filt
c_out[2] += pgnd

# Damping: R_damp from VBUS_FILT to PGND
r_damp[1] += vbus_filt
r_damp[2] += pgnd

ERC()
