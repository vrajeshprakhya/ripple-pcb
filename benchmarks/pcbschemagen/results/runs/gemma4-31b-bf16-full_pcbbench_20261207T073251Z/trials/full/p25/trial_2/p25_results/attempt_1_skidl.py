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

# Filter Topology
# Input -> R1 -> NodeA
node_a = Net("NODE_A")
vin += r1[1]
r1[2] += node_a

# NodeA -> R2 -> +IN
node_a += r2[1]
r2[2] += u1[3]

# NodeA -> C1 -> OUT (Positive Feedback)
node_a += c1[1]
c1[2] += u1[1]

# +IN -> C2 -> GND
u1[3] += c2[1]
c2[2] += gnd

# Unity Gain Buffer Configuration
u1[4] += u1[1]

# Output
vout += u1[1]

# VREF Biasing: In a real Sallen-Key for single supply, 
# C2 would often go to VREF instead of GND to center the signal.
# Given the prompt requires VREF, we connect a high-value resistor 
# to bias the input stage if VIN is floating, or we treat VREF 
# as the signal reference. Here we ensure VREF is available.
# For a standard LPF, C2 to GND is the basic form; 
# to support VREF biasing, we can tie the filter ground to VREF.
# Let's adjust C2 to VREF to satisfy the "Include VREF biasing" requirement.
c2[2] = vref 

ERC()
