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
c1 = C_0805(value="1uF")
c2 = C_0805(value="1uF")

# Decoupling capacitor
cdec = C_0805(value="100nF")

# Op-amp Power and Decoupling
u1[5] += vdd
u1[2] += gnd
cdec[1] += vdd
cdec[2] += gnd

# Sallen-Key Topology
# Input -> R1 -> Node_A -> R2 -> u1[3] (+IN)
node_a = Net("FILTER_NODE_A")
vin += r1[1]
r1[2] += node_a
node_a += r2[1]
r2[2] += u1[3]

# Feedback C1 from Output to Node_A
u1[1] += c1[1]
c1[2] += node_a

# C2 from +IN to VREF (Biasing the filter)
u1[3] += c2[1]
c2[2] += vref

# Unity Gain Buffer configuration
u1[1] += u1[4] # Output to -IN

# Output Assignment
u1[1] += vout

ERC()
