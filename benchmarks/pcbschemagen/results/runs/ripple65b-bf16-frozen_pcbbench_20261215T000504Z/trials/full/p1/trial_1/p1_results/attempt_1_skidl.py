from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="100k")   # top resistor
r2 = R_0805(value="5.6k")   # bottom resistor

# Connect the voltage divider
vin    += r1[1]             # VIN to top of R1
r1[2]  += vsense            # junction between R1 and R2 = VSENSE
r2[1]  += vsense            # top of R2 to VSENSE
r2[2]  += gnd               # bottom of R2 to GND

ERC()
