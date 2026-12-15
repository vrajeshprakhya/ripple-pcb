from skidl import *

# Define nets
vin   = Net("VIN")
vsense = Net("VSENSE")
gnd   = Net("GND")

# Instantiate resistors
r1 = Part("test", "R", value="100k", footprint="test:R_0805")
r2 = Part("test", "R", value="5.6k", footprint="test:R_0805")

# Connect the voltage divider
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

ERC()
