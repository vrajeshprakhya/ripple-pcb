from skidl import *

# Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors: R1 = R3 = 15k, R2 = R4 = 10k
r1 = R_0805(value="15k")
r2 = R_0805(value="10k")
r3 = R_0805(value="15k")
r4 = R_0805(value="10k")

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Differential amplifier connections
# VINP -> R3 -> +IN
vinp += r3[1]
r3[2] += u1[3]

# VREF -> R4 -> +IN
vref += r4[1]
r4[2] += u1[3]

# VINN -> R1 -> -IN
vinn += r1[1]
r1[2] += u1[4]

# -IN -> R2 -> VOUT
r2[1] += u1[4]
r2[2] += vout

# Op-amp output
u1[1] += vout

# Power and decoupling
u1[2] += gnd          # V-
u1[5] += vdd          # V+
c1[1] += vdd
c1[2] += gnd

ERC()
