from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="470k")
r2 = R_0805(value="27k")

# Connect the divider
vin += r1[1]
r1[2] += r2[1]
r2[2] += vsense

ERC()
