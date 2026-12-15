from skidl import *

# Nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template (0805)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Upper leg: VIN -> VSENSE
r1 = R_0805(value="47k")

# Lower leg: VSENSE -> GND
r2 = R_0805(value="2.7k")

# Connections
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

ERC()
