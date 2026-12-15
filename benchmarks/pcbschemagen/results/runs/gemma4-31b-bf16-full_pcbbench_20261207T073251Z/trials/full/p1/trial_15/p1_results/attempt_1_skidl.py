from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Define resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
# R1 = 180k, R2 = 10k for ~3.15V output from 60V input
r1 = R_0805(value="180k")
r2 = R_0805(value="10k")

# Connect the resistor divider
vin += r1[1]
r1[2] += vsense
vsense += r2[1]
r2[2] += gnd

ERC()
