from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template for 0805 package
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="56k")   # top resistor
r2 = R_0805(value="3.3k")  # bottom resistor

# Connect the voltage divider
vin    += r1[1]
r1[2]  += vsense
r2[1]  += vsense
r2[2]  += gnd

ERC()
