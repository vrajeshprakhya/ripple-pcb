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

# Instantiate Op-Amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Power and Decoupling
u1[5] += vdd    # V+
u1[2] += gnd    # V-
cdep = C_0805(value="100nF")
cdep[1] += vdd
cdep[2] += gnd

# Filter Components
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="1uF")
c2 = C_0805(value="1uF")

# Sallen-Key Connections
# Input path: VIN -> R1 -> R2 -> +IN
vin += r1[1]
node_mid = Net("filter_mid")
r1[2] += node_mid
node_mid += r2[1]
r2[2] += u1[3] # +IN

# Feedback path: node_mid -> C1 -> OUT
node_mid += c1[1]
c1[2] += u1[1] # OUT

# Reference path: +IN -> C2 -> VREF
u1[3] += c2[1]
c2[2] += vref

# Unity Gain configuration: OUT -> -IN
u1[1] += u1[4] # OUT to -IN

# Output assignment
vout += u1[1]

ERC()
