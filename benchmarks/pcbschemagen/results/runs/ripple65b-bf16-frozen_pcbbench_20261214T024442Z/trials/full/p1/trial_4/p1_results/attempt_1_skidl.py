from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template for 0805 footprint
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Top resistor: VIN to VSENSE
r1 = R_0805(value="130k")
r1[1] += vin
r1[2] += vsense

# Bottom resistor: VSENSE to GND
r2 = R_0805(value="7.5k")
r2[1] += vsense
r2[2] += gnd

ERC()
