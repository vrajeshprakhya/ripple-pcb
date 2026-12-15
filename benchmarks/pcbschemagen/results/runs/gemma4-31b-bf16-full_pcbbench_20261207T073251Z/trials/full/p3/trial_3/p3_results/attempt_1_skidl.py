from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd = Net("VDD")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Differential Amplifier Resistors
# Gain = R2/R1 = 7.5k / 10k = 0.75
# Vout = 0.75 * (VinP - VinN) + Vref
r1 = R_0805(value="10k")
r2 = R_0805(value="7.5k")
r3 = R_0805(value="10k")
r4 = R_0805(value="7.5k")

# Op-Amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Power and Decoupling
u1[5] += vdd
u1[2] += gnd
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Non-inverting path
vinp += r1[1]
r1[2] += u1[3]
u1[3] += r3[1] # Note: In a standard diff amp, R3 connects Pin 3 to VREF
# Correction: The standard diff amp topology:
# VinP -> R1 -> Pin 3; Pin 3 -> R3 -> Vref
# VinN -> R2 -> Pin 4; Pin 4 -> R4 -> Vout
# Let's rewire to match standard topology:
# R1=R2=10k, R3=R4=7.5k
# Wait, the prompt says R1=R3 and R2=R4. 
# Let's use: R1 (VinP to Pin3), R3 (Pin3 to Vref), R2 (VinN to Pin4), R4 (Pin4 to Vout)
# This means R1=R2 and R3=R4.
# To follow "R1=R3 and R2=R4": 
# VinP -> R1 -> Pin 3
# Pin 3 -> R2 -> Vref
# VinN -> R3 -> Pin 4
# Pin 4 -> R4 -> Vout
# Gain = R4/R3 = R2/R1. 
# R1=10k, R2=7.5k, R3=10k, R4=7.5k.

# Non-inverting path
vinp += r1[1]
r1[2] += u1[3]
u1[3] += r2[1]
r2[2] += vref

# Inverting path
vinn += r3[1]
r3[2] += u1[4]
u1[4] += r4[1]
r4[2] += vout

# Output
u1[1] += vout

ERC()
