from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="51k")
r2 = R_0805(value="3k")

# Connect divider: VIN -> R1 -> VSENSE -> R2 -> GND
vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += gnd

# VSENSE is the junction between R1 and R2
r1[2] += vsense
r2[1] += vsense

ERC()
