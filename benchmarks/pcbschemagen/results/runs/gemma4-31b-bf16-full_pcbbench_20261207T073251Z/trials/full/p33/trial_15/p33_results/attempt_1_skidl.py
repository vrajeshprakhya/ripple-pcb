from skidl import *

# Define nets
vin   = Net("VIN")
vref  = Net("VREF")
gnd   = Net("GND")

# Component Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Connect IC pins
u1[1] += vin   # IN
u1[2] += vref  # OUT
u1[3] += gnd   # GND

# Input Decoupling (Required 100nF + Bulk 10uF)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output Filtering
c3 = C_0805(value="1uF")
c3[1] += vref
c3[2] += gnd

ERC()
