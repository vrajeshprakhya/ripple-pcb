from skidl import *

# Define nets
vin   = Net("VIN")
vout  = Net("VOUT")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Filter components
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="10nF")
c2 = C_0805(value="1nF")

# Decoupling capacitor
cdep = C_0805(value="100nF")

# Power connections
u1[5] += vdd
u1[2] += gnd
cdep[1] += vdd
cdep[2] += gnd

# Sallen-Key Topology
# Input to R1
vin += r1[1]

# R1 to R2 and C1
node_a = Net("filter_node_a")
r1[2] += node_a
c1[1] += node_a

# R2 to Op-Amp +IN
r2[1] += node_a
u1[3] += r2[2]

# C1 feedback to Output
c1[2] += u1[1]

# C2 from +IN to VREF (biasing the filter stage)
u1[3] += c2[1]
c2[2] += vref

# Unity gain configuration (Voltage Follower)
u1[4] += u1[1]

# Output net
vout += u1[1]

ERC()
