from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# R1 = 180k, R2 = 10k to scale 60V -> ~3.16V
r1 = R_0805(value="180k")
r2 = R_0805(value="10k")
c1 = C_0805(value="100nF")

# Connections
vin += r1[1]
r1[2] += vsense
vsense += r2[1]
r2[2] += gnd

# Filter capacitor for ADC stability
vsense += c1[1]
c1[2] += gnd

ERC()
