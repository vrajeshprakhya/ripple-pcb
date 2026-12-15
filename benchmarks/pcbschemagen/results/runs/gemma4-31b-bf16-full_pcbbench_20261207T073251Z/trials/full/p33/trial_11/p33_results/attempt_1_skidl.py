from skidl import *

# Define nets
vin = Net("VIN")
vref = Net("VREF")
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Connect IC pins
u1[1] += vin    # Pin 1: IN
u1[2] += vref   # Pin 2: OUT
u1[3] += gnd    # Pin 3: GND

# Input filtering/decoupling
# 100nF mandatory decoupling
cin_dec = C_0805(value="100nF")
cin_dec[1] += vin
cin_dec[2] += gnd

# 10uF bulk input capacitor
cin_bulk = C_0805(value="10uF")
cin_bulk[1] += vin
cin_bulk[2] += gnd

# Output filtering
cout = C_0805(value="1uF")
cout[1] += vref
cout[2] += gnd

ERC()
