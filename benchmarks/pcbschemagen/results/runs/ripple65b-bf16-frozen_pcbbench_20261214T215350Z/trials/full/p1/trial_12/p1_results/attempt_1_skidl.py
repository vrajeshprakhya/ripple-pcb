from skidl import *

# Nets
vin     = Net("VIN")
v_sense = Net("VSENSE")
gnd     = Net("GND")

# Resistor template (0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Divider resistors: R1 = 100k (top), R2 = 5.6k (bottom)
r1 = R_0805(value="100k")
r2 = R_0805(value="5.6k")

# Connections
vin     += r1[1]
r1[2]   += v_sense
r2[1]   += v_sense
r2[2]   += gnd

ERC()
