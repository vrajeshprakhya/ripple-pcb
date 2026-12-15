from skidl import *

# Define nets
vin = Net("VIN")
gnd = Net("GND")
vref = Net("VREF")

# IC instantiation
u1 = Part("test", "REF3033", footprint="test:REF3033")
u1[1] += vin    # IN
u1[2] += vref   # OUT
u1[3] += gnd    # GND

# Passive templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling
# Mandatory 100nF decoupling between VDD (IN) and GND
cin_dec = C_0805(value="100nF")
cin_dec[1] += vin
cin_dec[2] += gnd

# Additional input bulk capacitor
cin_bulk = C_0805(value="1uF")
cin_bulk[1] += vin
cin_bulk[2] += gnd

# Output filtering capacitor
cout = C_0805(value="1uF")
cout[1] += vref
cout[2] += gnd

ERC()
