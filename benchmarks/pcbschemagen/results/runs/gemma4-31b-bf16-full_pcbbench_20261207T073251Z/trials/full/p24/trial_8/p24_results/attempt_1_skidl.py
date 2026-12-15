from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c1 = C_FILM() # Input capacitor
c2 = C_FILM() # Output capacitor
r1 = R_0805(value="100k") # Damping/Bleeder resistor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Input Stage: VBUS_IN to C1 and Inductor Terminal A
vbus_in += c1[1]
vbus_in += l1[1, 2, 3, 4, 5, 6]

# Filter Stage: Inductor Terminal B to VBUS_FILT
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Stage: VBUS_FILT to C2 and Damping Resistor
vbus_filt += c2[1]
vbus_filt += r1[1]

# Ground Connections: All return paths to PGND
c1[2] += pgnd
c2[2] += pgnd
r1[2] += pgnd

ERC()
