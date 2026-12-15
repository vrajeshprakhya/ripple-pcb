from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Template for resistors
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
# R1 = 170k (Standard E24), R2 = 10k (Standard E24)
r1 = R_0805(value="170k")
r2 = R_0805(value="10k")

# Connect resistor divider
# VIN -> R1 -> VSENSE -> R2 -> GND
vin += r1[1]
r1[2] += vsense
vsense += r2[1]
r2[2] += gnd

ERC()
