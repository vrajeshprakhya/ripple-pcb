from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Instantiate resistors
r1 = Part("test", "R", value="510k", footprint="test:R_0805")
r2 = Part("test", "R", value="30k", footprint="test:R_0805")

# Connect the voltage divider
vin += r1[1]
r1[2] += vsense
r2[1] += vsense
r2[2] += gnd

ERC()
