from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="180k")   # Top resistor: VIN to VSENSE
r2 = R_0805(value="10k")    # Bottom resistor: VSENSE to GND

# Connections
vin    += r1[1]
r1[2]  += vsense
r2[1]  += vsense
r2[2]  += gnd

ERC()
