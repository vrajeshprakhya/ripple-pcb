from skidl import *

# Define nets
vbus_in = Net("VBUS_IN")
vbus_filt = Net("VBUS_FILT")
pgnd = Net("PGND")

# Templates for passives
C_FILM_T = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
L_PWR_T = Part("test", "Inductor_power", TEMPLATE, footprint="test:Inductor_power")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c_in = C_FILM_T()
l_filter = L_PWR_T()
c_out = C_FILM_T()
r_damp = R_0805(value="100k")

# Input Stage: C_in and Inductor Terminal A
vbus_in += c_in[1]
c_in[2] += pgnd

# Inductor Terminal A (Pins 1-6) connected to VBUS_IN
l_filter[1, 2, 3, 4, 5, 6] += vbus_in

# Output Stage: Inductor Terminal B (Pins 7-12) to VBUS_FILT
l_filter[7, 8, 9, 10, 11, 12] += vbus_filt

# Output Capacitor and Damping Resistor
vbus_filt += c_out[1]
c_out[2] += pgnd

vbus_filt += r_damp[1]
r_damp[2] += pgnd

ERC()
