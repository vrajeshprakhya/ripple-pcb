from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template for 0805 package
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors with E24 values
r1 = R_0805(value="200k")
r2 = R_0805(value="12k")

# Connect the divider: VIN -> R1 -> VSENSE -> R2 -> GND
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

ERC()
