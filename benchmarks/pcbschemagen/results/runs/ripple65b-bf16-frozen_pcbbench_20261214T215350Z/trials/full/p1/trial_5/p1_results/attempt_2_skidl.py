from skidl import *

# Define nets
vin   = Net("VIN")
vsense = Net("VSENSE")
gnd   = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="160k")
r2 = R_0805(value="9.1k")

# Connect divider: VIN -> R1 -> VSENSE -> R2 -> GND
r1[1] += vin
r1[2] += vsense
r2[1] += vsense
r2[2] += gnd

ERC()
