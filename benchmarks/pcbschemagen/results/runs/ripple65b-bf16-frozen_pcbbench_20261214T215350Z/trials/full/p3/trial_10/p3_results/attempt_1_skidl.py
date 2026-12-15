from skidl import *

# Nets
vinp = Net("VINP")
vinn = Net("VINN")
vref = Net("VREF")
vout = Net("VOUT")
vdd = Net("VDD")
gnd = Net("GND")
ain = Net("AIN")
ain2 = Net("AIN2")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="10k")
r2 = R_0805(value="6.8k")
r3 = R_0805(value="10k")
r4 = R_0805(value="6.8k")

# Decoupling capacitor
c1 = C_0805(value="100nF")

# Op-amp
u1 = Part("test", "OPA328", footprint="test:OPA328")

# Differential amplifier connections
vinp += r1[1]
r1[2] += ain
r2[1] += ain
r2[2] += vref
u1[3] += ain

vinn += r3[1]
r3[2] += ain2
r4[1] += ain2
r4[2] += vout
u1[4] += ain2

u1[1] += vout

# Power connections
u1[5] += vdd
u1[2] += gnd

# Decoupling
c1[1] += vdd
c1[2] += gnd

ERC()
