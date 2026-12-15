from skidl import *

# Nets
vin = Net("VBUS_IN")
vout = Net("VBUS_FILT")
pgnd = Net("PGND")
node2 = Net("NODE2")

# Template for resistors
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Film capacitors (1uF 750V)
c1 = Part("test", "C_film", footprint="test:C_film")
c2 = Part("test", "C_film", footprint="test:C_film")

# Power inductor
u1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Damping resistors (4 x 1 ohm in series)
r1 = R_0805(value="1")
r2 = R_0805(value="1")
r3 = R_0805(value="1")
r4 = R_0805(value="1")

# Connections
# Input capacitor
c1[1] += vin
c1[2] += pgnd

# Damping resistor chain
vin += r1[1]
r1[2] += r2[1]
r2[2] += r3[1]
r3[2] += r4[1]
r4[2] += node2

# Power inductor: all A pins to node2, all B pins to vout
u1[1,2,3,4,5,6] += node2
u1[7,8,9,10,11,12] += vout

# Output capacitor
c2[1] += vout
c2[2] += pgnd

ERC()
