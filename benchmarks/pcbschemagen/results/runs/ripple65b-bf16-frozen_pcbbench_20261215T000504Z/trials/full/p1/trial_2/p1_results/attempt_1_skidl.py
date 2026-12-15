from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor divider: R1 from VIN to VSENSE, R2 from VSENSE to GND
r1 = Part("test", "R", value="82k", footprint="test:R_0805")
r2 = Part("test", "R", value="4.7k", footprint="test:R_0805")

# Connect divider
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

# Add 100nF filter capacitor at the output
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vsense
c1[2] += gnd

ERC()
