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

# Instantiate Op-Amp
u1 = Part("test", "OPA328", footprint="test:OPA328")
u1[5] += vdd    # V+
u1[2] += gnd    # V-
u1[1] += vout   # OUT

# Decoupling capacitor for IC
c_dec = C_0805(value="100nF")
c_dec[1] += vdd
c_dec[2] += gnd

# Differential Amplifier Resistors
# Gain = R2/R1 = 7.5k / 10k = 0.75
r1 = R_0805(value="10k") # Input P to -IN
r2 = R_0805(value="7.5k") # -IN to VOUT (Feedback)
r3 = R_0805(value="10k") # Input N to +IN
r4 = R_0805(value="7.5k") # +IN to VREF

# Connections for Inverting Path
vinp += r1[1]
r1[2] += u1[4] # Pin 4 is -IN
u1[4] += r2[1]
r2[2] += vout

# Connections for Non-Inverting Path
vinn += r3[1]
r3[2] += u1[3] # Pin 3 is +IN
u1[3] += r4[1]
r4[2] += vref

ERC()
