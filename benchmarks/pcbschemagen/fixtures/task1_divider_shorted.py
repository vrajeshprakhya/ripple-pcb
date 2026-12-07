# Grader smoke fixture, deliberately wrong: the divider's top resistor is shorted (VIN tied to VSENSE).
from skidl import *

vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

r1 = Part("test", "R", value="100k", footprint="test:R_0805")
r2 = Part("test", "R", value="5.6k", footprint="test:R_0805")

vin += r1[1], r1[2], vsense
vsense += r2[1]
r2[2] += gnd

ERC()
