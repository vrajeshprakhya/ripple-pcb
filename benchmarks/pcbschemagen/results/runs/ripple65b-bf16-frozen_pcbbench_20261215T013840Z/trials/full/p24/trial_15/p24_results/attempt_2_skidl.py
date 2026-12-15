from skidl import *

# Define nets
vin   = Net("VBUS_IN")
vout  = Net("VBUS_FILT")
gnd   = Net("PGND")

# Templates for multiple passives
C_FILM = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Input film capacitors (two in parallel)
c1a = C_FILM()
c1b = C_FILM()

# Output film capacitors (two in parallel)
c2a = C_FILM()
c2b = C_FILM()

# Damping resistor
r_damp = R_0805(value="47")

# Power inductor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Connect input capacitors: VBUS_IN to PGND
c1a[1] += vin
c1a[2] += gnd
c1b[1] += vin
c1b[2] += gnd

# Connect output capacitors: VBUS_FILT to PGND
c2a[1] += vout
c2a[2] += gnd
c2b[1] += vout
c2b[2] += gnd

# Connect power inductor: all pins of terminal A to VBUS_IN, terminal B to VBUS_FILT
l1[1,2,3,4,5,6] += vin
l1[7,8,9,10,11,12] += vout

# Connect damping resistor across the inductor
r_damp[1] += vin
r_damp[2] += vout

ERC()
