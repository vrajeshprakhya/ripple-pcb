from skidl import *

# Define Nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR_T = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate Components
# Input Capacitor
cin = C_FILM_T()
# Filter Inductor
l1 = L_PWR_T()
# Output Capacitor
cout = C_FILM_T()
# Damping Resistor
rdamp = R_0805(value="100k")

# Connections: Input Stage
vbus_in += cin[1]
cin[2] += pgnd

# Connections: Inductor (Power inductor has parallel pins for current)
# Terminal A: Pins 1-6
vbus_in += l1[1, 2, 3, 4, 5, 6]
# Terminal B: Pins 7-12
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# Connections: Output Stage
vbus_filt += cout[1]
cout[2] += pgnd

# Connections: Damping Resistor
vbus_filt += rdamp[1]
rdamp[2] += pgnd

ERC()
