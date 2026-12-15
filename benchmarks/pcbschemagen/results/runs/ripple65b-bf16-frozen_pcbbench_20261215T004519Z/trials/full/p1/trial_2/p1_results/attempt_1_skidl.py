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

# Connect divider
vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += vsense

# Connect filter capacitor
vsense += c1[1]
c1[2]  += gnd

ERC()
