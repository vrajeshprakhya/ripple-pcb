from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="100k")   # Top resistor
r2 = R_0805(value="5.6k")   # Bottom resistor

# Connect the voltage divider
vin    += r1[1]             # VIN to top of R1
r1[2]  += r2[1]             # R1 bottom to R2 top
r2[2]  += vsense            # R2 bottom to VSENSE output

ERC()
