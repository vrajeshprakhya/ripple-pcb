from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# R1 = 180k (High side), R2 = 10k (Low side)
r1 = R_0805(value="180k")
r2 = R_0805(value="10k")
c1 = C_0805(value="100nF")

# Connect the resistor divider
vin += r1[1]
r1[2] += r2[1]
r2[1] += vsense
r2[2] += gnd

# Connect the filter capacitor at the sense node
vsense += c1[1]
c1[2] += gnd

ERC()
