from skidl import *

# Define nets
vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

# Resistor template for 0805 SMD resistors
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors
r1 = R_0805(value="1.3M")   # Top resistor: VIN to VSENSE
r2 = R_0805(value="75k")    # Bottom resistor: VSENSE to GND

# Connect the voltage divider
vin    += r1[1]             # VIN to top of R1
r1[2]  += r2[1]             # R1 to R2 (junction = VSENSE)
r2[2]  += gnd               # Bottom of R2 to GND
vsense += r2[1]             # VSENSE at the junction

ERC()
