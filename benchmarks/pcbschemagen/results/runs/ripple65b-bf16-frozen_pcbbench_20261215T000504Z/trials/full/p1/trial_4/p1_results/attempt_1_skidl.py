from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="180k")   # Top resistor
r2 = R_0805(value="10k")    # Bottom resistor

# Connect divider: VIN -> R1 -> VSENSE -> R2 -> GND
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

ERC()
