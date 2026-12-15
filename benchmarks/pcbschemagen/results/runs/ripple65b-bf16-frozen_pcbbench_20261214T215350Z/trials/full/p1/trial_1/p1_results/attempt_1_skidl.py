from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template for multiple instances
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Top resistor: 180k from VIN to VSENSE
r1 = R_0805(value="180k")

# Bottom resistor: 10k from VSENSE to GND
r2 = R_0805(value="10k")

# Connect the voltage divider
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

ERC()
