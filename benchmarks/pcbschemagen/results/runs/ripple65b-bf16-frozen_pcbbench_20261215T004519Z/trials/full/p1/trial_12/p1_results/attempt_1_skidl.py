from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="100k")
r2 = R_0805(value="68k")
r3 = R_0805(value="3.9k")
r4 = R_0805(value="10k")

# Connect top divider chain: VIN -> r1 -> r2 -> r3 -> VSENSE
vin += r1[1]
r1[2] += r2[1]
r2[2] += r3[1]
r3[2] += vsense

# Connect bottom resistor: VSENSE -> r4 -> GND
vsense += r4[1]
r4[2] += gnd

ERC()
