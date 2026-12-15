from skidl import *

# Define Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd = Net("VDD")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate Components
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Resistors for Differential Amp (Gain = 1 using available E24 values)
r1 = R_0805(value="10k") # Input Positive
r2 = R_0805(value="10k") # Feedback
r3 = R_0805(value="10k") # Input Negative
r4 = R_0805(value="10k") # Reference

# Decoupling Capacitor
c1 = C_0805(value="100nF")

# Op-Amp Power and Decoupling
u1[5] += vdd
u1[2] += gnd
c1[1] += vdd
c1[2] += gnd

# Differential Amplifier Connections
# Non-inverting path: VINP -> R1 -> +IN; VREF -> R4 -> +IN
vinp += r1[1]
r1[2] += u1[3]
vref += r4[1]
r4[2] += u1[3]

# Inverting path: VINN -> R3 -> -IN; OUT -> R2 -> -IN
vinn += r3[1]
r3[2] += u1[4]
u1[1] += r2[1]
r2[2] += u1[4]

# Output
u1[1] += vout

ERC()
