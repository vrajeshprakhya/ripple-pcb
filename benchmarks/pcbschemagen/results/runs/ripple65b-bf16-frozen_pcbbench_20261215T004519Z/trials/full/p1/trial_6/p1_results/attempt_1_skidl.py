from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template (0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="180k")
r2 = R_0805(value="10k")

# Connect the voltage divider
vin    += r1[1]          # VIN to top of R1
r1[2]  += r2[1]          # R1 bottom to R2 top
r2[1]  += vsense         # R2 top to VSENSE node
r2[2]  += gnd            # R2 bottom to GND

ERC()
