from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
cin = C_FILM_T()
cout = C_FILM_T()
rdamp = R_0805(value="100k")
l_filter = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Input Stage: C-L
vbus_in += cin[1]
cin[2] += pgnd

# Inductor connections (Pins 1-6 are Terminal A, 7-12 are Terminal B)
vbus_in += l_filter[1, 2, 3, 4, 5, 6]

# Output Stage: L-C-R
l_filter[7, 8, 9, 10, 11, 12] += vbus_filt

vbus_filt += cout[1]
cout[2] += pgnd

vbus_filt += rdamp[1]
rdamp[2] += pgnd

ERC()
