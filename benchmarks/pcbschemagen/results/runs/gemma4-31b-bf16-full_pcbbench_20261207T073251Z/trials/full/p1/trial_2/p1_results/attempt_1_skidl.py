from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# R1: High side resistor (180k)
r1 = R_0805(value="180k")
# R2: Low side resistor (10k)
r2 = R_0805(value="10k")
# C1: Filter capacitor (100nF)
c1 = C_0805(value="100nF")

# Connections
# VIN -> R1 -> VSENSE
vin += r1[1]
r1[2] += vsense

# VSENSE -> R2 -> GND
vsense += r2[1]
r2[2] += gnd

# VSENSE -> C1 -> GND
vsense += c1[1]
c1[2] += gnd

ERC()
