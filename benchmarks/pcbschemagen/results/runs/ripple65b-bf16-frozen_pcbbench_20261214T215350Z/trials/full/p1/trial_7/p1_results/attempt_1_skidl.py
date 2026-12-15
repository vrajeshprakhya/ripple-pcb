from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="100k")
r2 = R_0805(value="5.6k")

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")

# Divider: VIN -> R1 -> VSENSE -> R2 -> GND
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

# Filter capacitor at VSENSE
c1[1] += vsense
c1[2] += gnd

ERC()
