from skidl import *

# Nets
vin = Net("VBUS_IN")
vout = Net("VBUS_FILT")
pgnd = Net("PGND")
vout_damp = Net("VOUT_DAMP")

# Templates
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Input capacitor bank: 5 x 1uF
c1_1 = C_FILM(value="1uF")
c1_2 = C_FILM(value="1uF")
c1_3 = C_FILM(value="1uF")
c1_4 = C_FILM(value="1uF")
c1_5 = C_FILM(value="1uF")

# Output capacitor bank: 5 x 1uF
c2_1 = C_FILM(value="1uF")
c2_2 = C_FILM(value="1uF")
c2_3 = C_FILM(value="1uF")
c2_4 = C_FILM(value="1uF")
c2_5 = C_FILM(value="1uF")

# Damping resistor
rd = R_0805(value="100")

# Power inductor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Connections for input caps
for c in [c1_1, c1_2, c1_3, c1_4, c1_5]:
    c[1] += vin
    c[2] += pgnd

# Connections for output caps
for c in [c2_1, c2_2, c2_3, c2_4, c2_5]:
    c[1] += vout_damp
    c[2] += pgnd

# Damping resistor
rd[1] += vout
rd[2] += vout_damp

# Inductor: terminal A (pins 1-6) to VBUS_IN, terminal B (pins 7-12) to VBUS_FILT
l1[1,2,3,4,5,6] += vin
l1[7,8,9,10,11,12] += vout

ERC()
