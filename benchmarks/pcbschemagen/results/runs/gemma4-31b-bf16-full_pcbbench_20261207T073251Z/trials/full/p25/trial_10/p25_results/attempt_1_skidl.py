from skidl import *

# Define nets
vin   = Net("VIN")
vout  = Net("VOUT")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Op-Amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Power and Decoupling
u1[5] += vdd
u1[2] += gnd
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# Sallen-Key Filter Components
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Signal Path
# VIN -> R1 -> Node1
node1 = Net("FILTER_NODE1")
vin += r1[1]
r1[2] += node1

# Node1 -> R2 -> +IN
u1[3] += r2[2]
r2[1] += node1

# Node1 -> C1 -> VOUT (Feedback)
node1 += c1[1]
c1[2] += vout

# +IN -> C2 -> VREF (Biasing)
u1[3] += c2[1]
c2[2] += vref

# Unity Gain Configuration: OUT -> -IN
u1[1] += vout
u1[4] += vout

ERC()
