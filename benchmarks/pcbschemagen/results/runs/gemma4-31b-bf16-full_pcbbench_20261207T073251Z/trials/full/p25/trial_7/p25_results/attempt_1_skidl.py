from skidl import *

# Define nets
vin   = Net("VIN")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")
vout  = Net("VOUT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
u1 = Part("test", "OPA328", footprint="test:OPA328")

r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="1uF")
c2 = C_0805(value="100nF")
cdec = C_0805(value="100nF")

# Power connections
u1[5] += vdd
u1[2] += gnd

# Decoupling capacitor
cdec[1] += vdd
cdec[2] += gnd

# Sallen-Key Filter Topology
# Node between R1 and R2
node_a = Net("FILTER_NODE_A")

# Input path
vin += r1[1]
r1[2] += node_a
node_a += r2[1]
r2[2] += u1[3] # Non-inverting input

# Feedback paths
node_a += c1[1]
c1[2] += u1[1] # Output feedback to node_a

# Biasing and stability
u1[3] += c2[1]
c2[2] += vref # Bias the filter to VREF

# Unity gain buffer configuration
u1[4] += u1[1]

# Output
vout += u1[1]

ERC()
