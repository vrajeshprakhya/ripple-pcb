from skidl import *

# Define nets
vin   = Net("VIN")
vsense = Net("VSENSE")
gnd   = Net("GND")

# Resistor template (0805 footprint)
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")

# Instantiate resistors for the divider
r1 = R_0805(value="82k")   # top resistor: VIN to VSENSE
r2 = R_0805(value="4.7k")  # bottom resistor: VSENSE to GND

# Capacitor template (0805 footprint) for filtering
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF") # filter capacitor at VSENSE

# Connect the voltage divider
vin    += r1[1]
r1[2]  += vsense
vsense += r2[1]
r2[2]  += gnd

# Connect the filter capacitor from VSENSE to GND
c1[1] += vsense
c1[2] += gnd

ERC()
