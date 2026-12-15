from skidl import *

# Define nets
vin   = Net("VIN")
vsense = Net("VSENSE")
gnd   = Net("GND")
vint  = Net("VINT")   # intermediate node between r2 and r3

# Resistor template (0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="100k")   # top resistor
r2 = R_0805(value="4.7k")   # bottom resistor part 1
r3 = R_0805(value="1k")     # bottom resistor part 2

# Connections
# Top resistor: VIN -> R1 -> VSENSE
r1[1] += vin
r1[2] += vsense

# Bottom resistor network: VSENSE -> R2 -> VINT -> R3 -> GND
r2[1] += vsense
r2[2] += vint

r3[1] += vint
r3[2] += gnd

ERC()
