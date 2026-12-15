from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate components
# R_high = 180k, R_low = 10k for ~3.15V output at 60V input
r_high = R_0805(value="180k")
r_low = R_0805(value="10k")
c_filter = C_0805(value="100nF")

# Connect resistor divider
vin += r_high[1]
r_high[2] += vsense
vsense += r_low[1]
r_low[2] += gnd

# Connect filter capacitor
vsense += c_filter[1]
c_filter[2] += gnd

ERC()
