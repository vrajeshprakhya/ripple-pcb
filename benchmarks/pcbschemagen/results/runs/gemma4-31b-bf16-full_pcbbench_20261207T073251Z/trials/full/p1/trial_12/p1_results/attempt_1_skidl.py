from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# R1 = 100k, R2 = 5.6k for ~3.17V output from 60V input
r1 = R_0805(value="100k")
r2 = R_0805(value="5.6k")
c1 = C_0805(value="100nF") # Filter capacitor for ADC stability

# Connections
vin += r1[1]
r1[2] += vsense
vsense += r2[1]
vsense += c1[1]

r2[2] += gnd
c1[2] += gnd

ERC()
