from skidl import *

# Define Nets
vin   = Net("VIN")
vout  = Net("VOUT")
vdd   = Net("VDD")
gnd   = Net("GND")
vref  = Net("VREF")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Components
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Filter Passives
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="1uF")
c2 = C_0805(value="1uF")

# Decoupling Capacitor
cdep = C_0805(value="100nF")

# Power Connections
u1[5] += vdd
u1[2] += gnd
cdep[1] += vdd
cdep[2] += gnd

# Sallen-Key Filter Topology
# Input -> R1 -> NodeA
net_a = Net("net_a")
vin += r1[1]
r1[2] += net_a

# NodeA -> R2 -> +IN
net_a += r2[1]
r2[2] += u1[3]

# NodeA -> C1 -> OUT (Positive Feedback)
net_a += c1[1]
c1[2] += u1[1]

# +IN -> C2 -> VREF (Biasing)
u1[3] += c2[1]
c2[2] += vref

# Unity Gain Feedback: OUT -> -IN
u1[1] += u1[4]

# Output
vout += u1[1]

ERC()
