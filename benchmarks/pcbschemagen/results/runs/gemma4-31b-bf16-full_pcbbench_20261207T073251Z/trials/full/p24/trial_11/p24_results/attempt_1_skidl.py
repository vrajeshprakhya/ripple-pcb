from skidl import *

# Define nets
vbus_in   = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd      = Net("PGND")

# Templates
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR_T  = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805   = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
cin   = C_FILM_T()
cout  = C_FILM_T()
l1    = L_PWR_T()
rdamp = R_0805(value="100k")

# Input Capacitor: VBUS_IN to PGND
cin[1] += vbus_in
cin[2] += pgnd

# Power Inductor: VBUS_IN to VBUS_FILT
# Terminal A (Pins 1-6) connect to VBUS_IN
l1[1, 2, 3, 4, 5, 6] += vbus_in
# Terminal B (Pins 7-12) connect to VBUS_FILT
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Capacitor: VBUS_FILT to PGND
cout[1] += vbus_filt
cout[2] += pgnd

# Damping Resistor: VBUS_FILT to PGND
rdamp[1] += vbus_filt
rdamp[2] += pgnd

ERC()
