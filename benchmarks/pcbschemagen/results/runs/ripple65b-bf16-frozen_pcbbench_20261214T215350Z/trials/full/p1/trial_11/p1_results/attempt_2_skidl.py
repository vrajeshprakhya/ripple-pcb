from skidl import *

# Define nets
VIN    = Net("VIN")
VSENSE = Net("VSENSE")
GND    = Net("GND")

# Resistor template (0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate divider resistors
r1 = R_0805(value="470k")   # Top resistor: VIN to VSENSE
r2 = R_0805(value="27k")    # Bottom resistor: VSENSE to GND

# Connect the divider
VIN    += r1[1]
r1[2]  += VSENSE
VSENSE += r2[1]
r2[2]  += GND

ERC()
