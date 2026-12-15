from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")

# Resistor template for 0805 package
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate divider resistors
r1 = R_0805(value="56k")
r2 = R_0805(value="3.3k")

# Connect the divider: VIN -> R1 -> R2 -> VSENSE
vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += vsense

ERC()
