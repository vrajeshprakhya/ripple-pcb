from skidl import *

# Define nets
vin   = Net("VIN")
gnd   = Net("GND")
vref  = Net("VREF")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Instantiate Capacitors
cin_bulk = C_0805(value="1uF")      # Input bulk filter
cin_decouple = C_0805(value="100nF") # IC decoupling
cout = C_0805(value="1uF")          # Output filter

# Connections
# Input stage
vin += cin_bulk[1]
cin_bulk[2] += gnd

vin += cin_decouple[1]
cin_decouple[2] += gnd

# IC Connections
u1[1] += vin   # Pin 1: IN
u1[2] += vref  # Pin 2: OUT
u1[3] += gnd   # Pin 3: GND

# Output stage
vref += cout[1]
cout[2] += gnd

ERC()
