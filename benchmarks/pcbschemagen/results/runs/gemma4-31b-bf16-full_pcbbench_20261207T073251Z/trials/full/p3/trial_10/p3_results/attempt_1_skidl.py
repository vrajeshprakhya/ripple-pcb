from skidl import *

# Define nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Op-Amp
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[5] += vdd    # V+
u1[2] += gnd    # V-

# Decoupling capacitor
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

# Resistors for differential amplifier
# Gain = R2/R1 = 7.5k / 10k = 0.75
r1 = R_0805(value="10k") # Input P
r2 = R_0805(value="7.5k") # Feedback
r3 = R_0805(value="10k") # Input N
r4 = R_0805(value="7.5k") # Reference

# Connections
# Inverting path: VINP -> R1 -> Pin 4; Pin 1 -> R2 -> Pin 4
vinp += r1[1]
r1[2] += u1[4]
u1[1] += r2[1]
r2[2] += u1[4]

# Non-inverting path: VINN -> R3 -> Pin 3; Pin 3 -> R4 -> VREF
vinn += r3[1]
r3[2] += u1[3]
u1[3] += r4[1]
r4[2] += vref

# Output
vout += u1[1]

ERC()
