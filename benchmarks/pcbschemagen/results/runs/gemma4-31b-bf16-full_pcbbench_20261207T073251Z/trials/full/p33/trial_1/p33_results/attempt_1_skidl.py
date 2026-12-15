from skidl import *

# Define nets
vin = Net("VIN")
gnd = Net("GND")
vref = Net("VREF")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate IC
u1 = Part("test", "REF3033", footprint="test:REF3033")

# Connections for REF3033
# Pin 1: IN, Pin 2: OUT, Pin 3: GND
u1[1] += vin
u1[2] += vref
u1[3] += gnd

# Decoupling and Filtering
# 100nF decoupling capacitor (Required for every IC)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Input bulk capacitor for stability
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output filter capacitor
c3 = C_0805(value="1uF")
c3[1] += vref
c3[2] += gnd

ERC()
