from skidl import *

# Define nets
vbus_in   = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd      = Net("PGND")

# Templates for passives
C_FILM_TMP = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805    = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
cin   = C_FILM_TMP()
cout  = C_FILM_TMP()
rdamp = R_0805(value="100k")
l1    = Part("test", "Inductor_power", footprint="test:Inductor_power")

# --- Input Stage ---
# Input capacitor from VBUS_IN to PGND
cin[1] += vbus_in
cin[2] += pgnd

# Inductor Terminal A (Pins 1-6) connected to VBUS_IN
l1[1, 2, 3, 4, 5, 6] += vbus_in

# --- Output Stage ---
# Inductor Terminal B (Pins 7-12) connected to VBUS_FILT
l1[7, 8, 9, 10, 11, 12] += vbus_filt

# Output capacitor from VBUS_FILT to PGND
cout[1] += vbus_filt
cout[2] += pgnd

# Damping resistor from VBUS_FILT to PGND
rdamp[1] += vbus_filt
rdamp[2] += pgnd

ERC()
