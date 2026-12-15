from skidl import *

# Nets
vin  = Net("VBUS_IN")
vout = Net("VBUS_FILT")
gnd  = Net("PGND")

# Internal nodes for inductor terminals
l1_a = Net("L1_A")
l1_b = Net("L1_B")

# Film capacitors (1uF, 750V)
c1 = Part("test", "C_film", value="1uF", footprint="test:C_film")
c2 = Part("test", "C_film", value="1uF", footprint="test:C_film")

# Power inductor
l1 = Part("test", "Inductor_power", footprint="test:Inductor_power")

# Damping components
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
r1 = R_0805(value="100")
c3 = C_0805(value="100nF")

# Connections: Input capacitor
c1[1] += vin
c1[2] += gnd

# Connections: Output capacitor
c2[1] += vout
c2[2] += gnd

# Inductor: pins 1-6 to l1_a, pins 7-12 to l1_b
l1[1,2,3,4,5,6] += l1_a
l1[7,8,9,10,11,12] += l1_b

# Connect input to inductor A side, inductor B side to output
vin += l1_a
l1_b += vout

# Damping network: R1 + C3 in series across inductor
r1[1] += l1_a
r1[2] += c3[1]
c3[2] += l1_b

ERC()
