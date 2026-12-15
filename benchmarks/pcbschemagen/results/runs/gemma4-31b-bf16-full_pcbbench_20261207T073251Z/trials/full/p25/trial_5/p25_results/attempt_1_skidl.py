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

# Instantiate Op-Amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Power and Decoupling
u1[5] += vdd
u1[2] += gnd
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# Filter Components
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Sallen-Key Topology
# Input to first resistor
vin += r1[1]

# Node between R1 and R2
node_a = Net("FILTER_NODE_A")
r1[2] += node_a
r2[1] += node_a

# Feedback capacitor from node_a to output
c1[1] += node_a
c1[2] += u1[1]

# Second resistor to non-inverting input
r2[2] += u1[3]

# Filter capacitor from non-inverting input to VREF
c2[1] += u1[3]
c2[2] += vref

# Unity gain configuration (Output to Inverting Input)
u1[1] += u1[4]

# Output connection
u1[1] += vout

ERC()
