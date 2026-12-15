from skidl import *

vin = Net("VIN")
vref = Net("VREF")
gnd = Net("GND")

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

u1 = Part("test", "REF3033", footprint="test:REF3033")

# Input RC filter
r1 = R_0805(value="1k")
c1 = C_0805(value="100nF")
vin += r1[1]
r1[2] += u1[1]
c1[1] += u1[1]
c1[2] += gnd

# Output decoupling
c2 = C_0805(value="100nF")
c3 = C_0805(value="10uF")
u1[2] += vref
c2[1] += vref
c2[2] += gnd
c3[1] += vref
c3[2] += gnd

# Ground connection
u1[3] += gnd

ERC()
