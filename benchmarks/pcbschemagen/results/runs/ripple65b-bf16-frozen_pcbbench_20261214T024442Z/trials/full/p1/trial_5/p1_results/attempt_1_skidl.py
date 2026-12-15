from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template (0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1a = R_0805(value="43k")   # top part of divider
r1b = R_0805(value="39k")   # bottom part of top resistor
r2  = R_0805(value="4.7k")  # bottom resistor

# Connect the resistor divider
vin    += r1a[1]
r1a[2] += r1b[1]
r1b[2] += vsense
vsense += r2[1]
r2[2]  += gnd

ERC()
