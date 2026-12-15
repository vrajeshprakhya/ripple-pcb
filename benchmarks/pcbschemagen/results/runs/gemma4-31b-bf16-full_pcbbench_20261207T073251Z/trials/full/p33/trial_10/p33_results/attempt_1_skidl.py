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

# Input Decoupling (100nF and 1uF)
cin1 = C_0805(value="100nF")
cin1[1] += vin
cin1[2] += gnd

cin2 = C_0805(value="1uF")
cin2[1] += vin
cin2[2] += gnd

# Output Filtering (1uF)
cout1 = C_0805(value="1uF")
cout1[1] += vref
cout1[2] += gnd

ERC()
