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

# Instantiate components
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Filter components
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Decoupling capacitor
cdep = C_0805(value="100nF")

# Power connections
u1[5] += vdd
u1[2] += gnd
cdep[1] += vdd
cdep[2] += gnd

# Sallen-Key Topology
node_a = Net("node_a")

# Input stage
vin += r1[1]
r1[2] += node_a

# Second resistor to non-inverting input
node_a += r2[1]
r2[2] += u1[3]

# Feedback capacitor C1 from node_a to output
node_a += c1[1]
c1[2] += u1[1]

# Biasing capacitor C2 from non-inverting input to VREF
u1[3] += c2[1]
c2[2] += vref

# Unity gain feedback (Voltage Follower)
u1[1] += u1[4]

# Output connection
u1[1] += vout

ERC()
