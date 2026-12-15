from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# R1: Upper resistor for divider (180k)
r1 = R_0805(value="180k")
# R2: Lower resistor for divider (10k)
r2 = R_0805(value="10k")
# C1: Filtering capacitor for ADC sense node
c1 = C_0805(value="100nF")

# Connect the resistor divider
vin += r1[1]
r1[2] += vsense
vsense += r2[1]
r2[2] += gnd

# Connect the filter capacitor
vsense += c1[1]
c1[2] += gnd

ERC()
