from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c1 = C_FILM_T(value="1uF") # Input capacitor
c2 = C_FILM_T(value="1uF") # Output capacitor
r1 = R_0805(value="100k")  # Damping resistor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Input stage: VBUS_IN -> C1 and L1
vbus_in += c1[1]
c1[2] += pgnd

# Inductor connections
# Terminal A: pins 1-6
l1[1, 2, 3, 4, 5, 6] += vbus_in
# Terminal B: pins 7-12
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# Output stage: VBUS_FILT -> C2 and R1
vbus_filt += c2[1]
c2[2] += pgnd

vbus_filt += r1[1]
r1[2] += pgnd

ERC()
