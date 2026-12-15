from skidl import *

# Define nets
vin = Net("VIN")
vsense = Net("VSENSE")
gnd = Net("GND")

# Define resistor template
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
# R_high = 180k, R_low = 10k
# Vout = 60V * (10k / (180k + 10k)) = 3.15V (Safe for 3.3V ADC)
r_high = R_0805(value="180k")
r_low = R_0805(value="10k")

# Connect the divider
vin += r_high[1]
r_high[2] += vsense
vsense += r_low[1]
r_low[2] += gnd

ERC()
