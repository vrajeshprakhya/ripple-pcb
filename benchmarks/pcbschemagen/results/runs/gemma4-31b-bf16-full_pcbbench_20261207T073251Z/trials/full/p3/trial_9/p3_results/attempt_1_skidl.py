from skidl import *

# Define Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Components
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Resistors for Differential Amp (Gain = 7.5k / 10k = 0.75)
r1 = R_0805(value="10k") # Input positive to inverting
r2 = R_0805(value="7.5k") # Feedback
r3 = R_0805(value="10k") # Input negative to non-inverting
r4 = R_0805(value="7.5k") # Non-inverting to VREF

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Op-Amp Power and Decoupling
u1[5] += vdd
u1[2] += gnd
c1[1] += vdd
c1[2] += gnd

# Differential Amplifier Connections
# Inverting path: VINP -> R1 -> Pin 4; Pin 4 -> R2 -> VOUT
vinp += r1[1]
r1[2] += u1[4]
u1[4] += r2[1]
r2[2] += vout

# Non-inverting path: VINN -> R3 -> Pin 3; Pin 3 -> R4 -> VREF
vinn += r3[1]
r3[2] += u1[3]
u1[3] += r4[1]
r4[2] += vref

# Output connection
u1[1] += vout

ERC()
