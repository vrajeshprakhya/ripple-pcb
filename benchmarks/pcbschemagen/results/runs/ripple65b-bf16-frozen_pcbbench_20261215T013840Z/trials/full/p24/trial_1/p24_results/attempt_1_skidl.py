from skidl import *

# Nets
vin = Net("VBUS_IN")
vout = Net("VBUS_FILT")
pgnd = Net("PGND")
n1 = Net("N1")
n2 = Net("N2")

# Templates
C_film = Part("test", "C_film", TEMPLATE, footprint="test:C_film")
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate components
c1 = C_film(value="1uF")
c2 = C_film(value="1uF")
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")
r1 = R_0805(value="1k")

# Connections
vin += c1[1]
c1[2] += n1

l1[1,2,3,4,5,6] += n1
l1[7,8,9,10,11,12] += n2

n2 += r1[1]
r1[2] += vout

vout += c2[1]
c2[2] += pgnd

ERC()
