from skidl import *

vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="180k")
r2 = R_0805(value="10k")

r1[1] += vin
r1[2] += vsense
r2[1] += vsense
r2[2] += gnd

ERC()
