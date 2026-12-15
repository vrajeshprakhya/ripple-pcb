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

# Power connections
u1[5] += vdd
u1[2] += gnd

# Decoupling capacitor for IC
cdec = C_0805(value="100nF")
cdec[1] += vdd
cdec[2] += gnd

# Filter Components
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")

# Sallen-Key Topology
# Signal path: VIN -> R1 -> NodeA -> R2 -> +IN
node_a = Net("node_a")

vin += r1[1]
r1[2] += node_a
node_a += r2[1]
r2[2] += u1[3] # +IN

# Feedback path for Sallen-Key: NodeA -> C1 -> OUT
node_a += c1[1]
c1[2] += u1[1] # OUT

# Reference path: +IN -> C2 -> VREF
u1[3] += c2[1]
c2[2] += vref

# Unity gain configuration: -IN connected to OUT
u1[4] += u1[1]

# Final output
vout += u1[1]

ERC()
