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
u1[5] += vdd    # V+
u1[2] += gnd    # V-

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Sallen-Key Filter Components
r1 = R_0805(value="10k")
r2 = R_0805(value="10k")
c1 = C_0805(value="1uF")
c2 = C_0805(value="1uF")

# Signal Path
# VIN -> R1 -> Node_A
node_a = Net("FILTER_NODE_A")
vin += r1[1]
r1[2] += node_a

# Node_A -> R2 -> +IN
u1[3] += r2[2]
node_a += r2[1]

# Positive Feedback: Node_A -> C1 -> VOUT
node_a += c1[1]
c1[2] += vout

# Reference: +IN -> C2 -> VREF
u1[3] += c2[1]
c2[2] += vref

# Unity Gain Configuration: OUT -> -IN
u1[1] += vout
u1[4] += vout

ERC()
