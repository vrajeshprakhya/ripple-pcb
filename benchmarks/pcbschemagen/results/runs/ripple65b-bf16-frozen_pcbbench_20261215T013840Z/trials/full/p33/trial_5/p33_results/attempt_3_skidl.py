from skidl import *

# Nets
vin  = Net("VIN")
vref = Net("VREF")
gnd  = Net("GND")

# IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Resistors
r1 = R_0805(value="1k")
r2 = R_0805(value="1k")

# Capacitors
c1 = C_0805(value="100nF")  # input decoupling
c2 = C_0805(value="10uF")   # input bulk
c3 = C_0805(value="100nF")  # output decoupling on OUT pin
c4 = C_0805(value="10uF")   # output bulk on VREF
c5 = C_0805(value="100nF")  # additional output decoupling on VREF

# Input filtering: VIN -> R1 -> REF3033 IN
vin += r1[1]
r1[2] += u1[1]

# Input decoupling: 100nF and 10uF from IN to GND
u1[1] += c1[1]
c1[2] += gnd
u1[1] += c2[1]
c2[2] += gnd

# Output decoupling directly on OUT pin to GND
u1[2] += c3[1]
c3[2] += gnd

# Output filtering: REF3033 OUT -> R2 -> VREF
u1[2] += r2[1]
r2[2] += vref

# Output decoupling on VREF to GND
vref += c4[1]
c4[2] += gnd
vref += c5[1]
c5[2] += gnd

# Ground connection
u1[3] += gnd

ERC()
