from skidl import *

vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="100k")
r2 = R_0805(value="5.6k")

vin += r1[1]
r1[2] += vsense
vsense += r2[1]
r2[2] += gnd

ERC()
