from skidl import *

# Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd  = Net("VDD")
gnd  = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Resistors: R1=R3=15k, R2=R4=10k (gain = 10k/15k = 2/3)
r1 = R_0805(value="15k")
r2 = R_0805(value="10k")
r3 = R_0805(value="15k")
r4 = R_0805(value="10k")

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Power connections
u1[5] += vdd
u1[2] += gnd
c1[1] += vdd
c1[2] += gnd

# Output
u1[1] += vout

# Non-inverting input network (VINP -> R1 -> +IN, +IN -> R2 -> VREF)
r1[1] += vinp
r1[2] += u1[3]
r2[1] += u1[3]
r2[2] += vref

# Inverting input network (VINN -> R3 -> -IN, -IN -> R4 -> VOUT)
r3[1] += vinn
r3[2] += u1[4]
r4[1] += u1[4]
r4[2] += vout

ERC()
