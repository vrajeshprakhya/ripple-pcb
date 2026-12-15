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
u1[1] += vin   # Pin 1: IN
u1[2] += vref  # Pin 2: OUT
u1[3] += gnd   # Pin 3: GND

# Input Filtering and Decoupling
# Bulk input capacitor
cin_bulk = C_0805(value="1uF")
cin_bulk[1] += vin
cin_bulk[2] += gnd

# Required 100nF decoupling capacitor for the IC
cin_decouple = C_0805(value="100nF")
cin_decouple[1] += vin
cin_decouple[2] += gnd

# Output Filtering
cout = C_0805(value="1uF")
cout[1] += vref
cout[2] += gnd

ERC()
