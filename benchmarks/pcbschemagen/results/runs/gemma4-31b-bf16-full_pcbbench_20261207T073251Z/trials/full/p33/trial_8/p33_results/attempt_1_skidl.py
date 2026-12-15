from skidl import *

# Define nets
vin = Net("VIN")
vref = Net("VREF")
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate the Voltage Reference
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin    # IN
u1[2] += vref   # OUT
u1[3] += gnd    # GND

# Input Decoupling
# 100nF decoupling capacitor (Required by prompt for every IC VDD)
cin1 = C_0805(value="100nF")
cin1[1] += vin
cin1[2] += gnd

# Additional input bulk capacitor for filtering
cin2 = C_0805(value="1uF")
cin2[1] += vin
cin2[2] += gnd

# Output Decoupling/Filtering
cout1 = C_0805(value="1uF")
cout1[1] += vref
cout1[2] += gnd

ERC()
