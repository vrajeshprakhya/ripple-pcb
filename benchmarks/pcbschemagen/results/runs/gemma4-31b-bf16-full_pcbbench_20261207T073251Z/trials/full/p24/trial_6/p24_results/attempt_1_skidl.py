from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
cin = C_FILM(value="1uF")
cout = C_FILM(value="1uF")
rdamp = R_0805(value="100k")

# Power inductor: Pins 1-6 are Terminal A, Pins 7-12 are Terminal B
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Input Stage: VBUS_IN -> C_in -> PGND
vbus_in += cin[1]
cin[2] += pgnd

# Inductor Connection: VBUS_IN -> L1(A) | L1(B) -> VBUS_FILT
vbus_in += l1[1, 2, 3, 4, 5, 6]
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Stage: VBUS_FILT -> C_out -> PGND
vbus_filt += cout[1]
cout[2] += pgnd

# Damping Resistor: VBUS_FILT -> R_damp -> PGND
vbus_filt += rdamp[1]
rdamp[2] += pgnd

ERC()
