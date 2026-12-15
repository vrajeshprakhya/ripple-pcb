from skidl import *

# Define nets
vin = Net("VIN")
vref = Net("VREF")
gnd = Net("GND")

# Instantiate REF3033
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
r1 = R_0805(value="100")
r2 = R_0805(value="100")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")

# Connect input: VIN -> R1 -> IN, with C1 from IN to GND
vin += r1[1]
r1[2] += u1[1]
c1[1] += u1[1]
c1[2] += gnd

# Connect ground
u1[3] += gnd

# Connect output: OUT -> C2 to GND, and OUT -> R2 -> VREF -> C3 to GND
u1[2] += c2[1]
c2[2] += gnd
u1[2] += r2[1]
r2[2] += vref
c3[1] += vref
c3[2] += gnd

ERC()
