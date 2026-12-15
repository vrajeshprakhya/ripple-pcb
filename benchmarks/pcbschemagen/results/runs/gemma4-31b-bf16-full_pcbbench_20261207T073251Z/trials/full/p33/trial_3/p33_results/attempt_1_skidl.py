from skidl import *

# Define nets
vin = Net("VIN")
gnd = Net("GND")
vref = Net("VREF")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# IC Connections
u1[1] += vin    # Pin 1: IN
u1[2] += vref   # Pin 2: OUT
u1[3] += gnd    # Pin 3: GND

# Input Decoupling
# 100nF required decoupling
c_in_dec = C_0805(value="100nF")
c_in_dec[1] += vin
c_in_dec[2] += gnd

# Additional input bulk capacitor for stability
c_in_bulk = C_0805(value="10uF")
c_in_bulk[1] += vin
c_in_bulk[2] += gnd

# Output Filtering
c_out = C_0805(value="1uF")
c_out[1] += vref
c_out[2] += gnd

ERC()
