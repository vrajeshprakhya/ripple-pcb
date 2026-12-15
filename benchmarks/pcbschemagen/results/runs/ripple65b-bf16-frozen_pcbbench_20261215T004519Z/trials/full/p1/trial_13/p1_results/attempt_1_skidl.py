from skidl import *

# Nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Upper divider resistor: VIN -> node
r1 = R_0805(value="100k")

# Lower divider resistor: node -> GND
r2 = R_0805(value="5.6k")

# Output filter capacitor
c1 = C_0805(value="100nF")

# Connections: VIN -- R1 --+-- R2 -- GND
vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += gnd

# Divider node = VSENSE
r1[2]  += vsense
r2[1]  += vsense

# Output filter cap from VSENSE to GND
c1[1]  += vsense
c1[2]  += gnd

ERC()
