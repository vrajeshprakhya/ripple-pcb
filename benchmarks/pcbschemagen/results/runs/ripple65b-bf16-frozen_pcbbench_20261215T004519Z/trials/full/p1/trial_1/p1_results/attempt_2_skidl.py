from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template for 0805 footprint
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate divider resistors
r1 = R_0805(value="82k")   # upper leg: VIN to VSENSE
r2 = R_0805(value="4.7k")  # lower leg: VSENSE to GND

# Connect the divider
vin    += r1[1]
r1[2]  += vsense
r2[1]  += vsense
r2[2]  += gnd

ERC()
