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

# Differential Amplifier Resistors
# Gain = R_feedback / R_input = 7.5k / 10k = 0.75
r1 = R_0805(value="10k") # VINP to +IN
r2 = R_0805(value="10k") # VINN to -IN
r3 = R_0805(value="7.5k") # +IN to VREF
r4 = R_0805(value="7.5k") # -IN to VOUT

# Decoupling Capacitor
c1 = C_0805(value="100nF")

# Connections - Power
u1[5] += vdd
u1[2] += gnd
c1[1] += vdd
c1[2] += gnd

# Connections - Non-Inverting Path
vinp += r1[1]
r1[2] += u1[3]
u1[3] += r3[1]
r3[2] += vref

# Connections - Inverting Path
vinn += r2[1]
r2[2] += u1[4]
u1[4] += r4[1]
r4[2] += u1[1]

# Output
vout += u1[1]

ERC()
