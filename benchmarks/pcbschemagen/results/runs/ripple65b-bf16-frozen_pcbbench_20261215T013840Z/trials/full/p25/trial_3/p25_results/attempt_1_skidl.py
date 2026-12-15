from skidl import *

# Nets
vin   = Net("VIN")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")
vout  = Net("VOUT")
nodeA = Net("NODE_A")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")
r3 = R_0805(value="100k")
r4 = R_0805(value="100k")

# Capacitors
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")

# Op amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Connections
# Input coupling
vin += c1[1]
c1[2] += nodeA

# Bias network for +IN
nodeA += r1[1]
r1[2] += vref

# Op amp power
u1[5] += vdd
u1[2] += gnd

# Op amp inputs
u1[3] += nodeA
u1[4] += vout

# Op amp output
u1[1] += vout

# Feedback network
vout += r2[1]
r2[2] += vref
vout += c2[1]
c2[2] += vref

# VREF divider
vdd += r3[1]
r3[2] += vref
vref += r4[1]
r4[2] += gnd

# VREF bypass
vref += c3[1]
c3[2] += gnd

# Decoupling
vdd += c4[1]
c4[2] += gnd

ERC()
