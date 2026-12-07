# Grader smoke fixture, deliberately wrong: VSENSE tied to GND, VIN floating on one resistor.
from skidl import *
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")
r1 = Part("test", "R", value="100k", footprint="test:R_0805")
vin += r1[1]
r1[2] += vsense
vsense += gnd
ERC()
