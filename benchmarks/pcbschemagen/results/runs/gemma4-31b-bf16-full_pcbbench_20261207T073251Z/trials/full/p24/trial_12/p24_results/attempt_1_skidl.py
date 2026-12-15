from skidl import *

# Define Nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate Components
# Input Capacitor
cin = C_FILM_T()
# Output Capacitor
cout = C_FILM_T()
# Damping Resistor
rdamp = R_0805(value="100k")
# Power Inductor
l_power = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Connections: Input Stage
vbus_in += cin[1]
cin[2] += pgnd

# Connections: Inductor
# Pins 1-6 are Terminal A
l_power[1, 2, 3, 4, 5, 6] += vbus_in
# Pins 7-12 are Terminal B
l_power[7, 8, 9, 10, 11, 12] += vbus_filt

# Connections: Output Stage
vbus_filt += cout[1]
cout[2] += pgnd

# Connections: Damping Resistor (Parallel to cout)
vbus_filt += rdamp[1]
rdamp[2] += pgnd

ERC()
