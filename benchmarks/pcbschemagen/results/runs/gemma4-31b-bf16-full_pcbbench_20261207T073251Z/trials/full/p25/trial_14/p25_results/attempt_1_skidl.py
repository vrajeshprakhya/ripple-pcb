from skidl import *

# Define nets
vin   = Net("VIN")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")
vout  = Net("VOUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# IC instantiation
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
c1 = C_0805(value="1uF")
c2 = C_0805(value="1uF")
rbias = R_0805(value="100k") # Biasing resistor to VREF

# Filter Connections
# Input -> R1 -> NodeA -> R2 -> +IN
node_a = Net("NODE_A")
vin += r1[1]
r1[2] += node_a
node_a += r2[1]
r2[2] += u1[3]

# NodeA -> C1 -> OUT
node_a += c1[1]
c1[2] += u1[1]

# +IN -> C2 -> GND
u1[3] += c2[1]
c2[2] += gnd

# Unity Gain Buffer: OUT -> -IN
u1[1] += u1[4]

# Biasing the input to VREF for single supply operation
# Connect VREF to the input path via a high resistance to set DC offset
vref += rbias[1]
rbias[2] += vin

# Output assignment
vout += u1[1]

ERC()
