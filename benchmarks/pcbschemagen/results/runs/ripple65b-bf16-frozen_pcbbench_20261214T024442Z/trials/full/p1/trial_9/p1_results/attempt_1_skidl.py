from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="62k")   # Top resistor: VIN to VSENSE
r2 = R_0805(value="3.6k")  # Bottom resistor: VSENSE to GND

# Connect divider
r1[1] += vin
r1[2] += vsense
r2[1] += vsense
r2[2] += gnd

ERC()
