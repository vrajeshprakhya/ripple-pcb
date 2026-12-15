from skidl import *

# Define nets
vin   = Net("VIN")
vsense = Net("VSENSE")
gnd   = Net("GND")

# Resistor template for 0805 footprint
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Voltage divider resistors
r1 = R_0805(value="82k")   # top resistor: VIN -> VSENSE
r2 = R_0805(value="4.7k")  # bottom resistor: VSENSE -> GND

# Connections
vin    += r1[1]
r1[2]  += vsense
r2[1]  += vsense
r2[2]  += gnd

ERC()
