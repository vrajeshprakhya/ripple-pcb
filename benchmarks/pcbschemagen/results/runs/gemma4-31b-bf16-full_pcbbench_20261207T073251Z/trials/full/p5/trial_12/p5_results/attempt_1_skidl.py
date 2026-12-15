from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate LDO
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# Connect LDO pins
u1[3] += vin    # INPUT
u1[1] += gnd    # ADJ/GND
u1[2] += vout   # OUTPUT_1
u1[4] += vout   # OUTPUT_2

# Input filtering and decoupling
cin = C_0805(value="10uF")
cin[1] += vin
cin[2] += gnd

# Mandatory 100nF decoupling for IC VDD (Pin 3)
cdec = C_0805(value="100nF")
cdec[1] += vin
cdec[2] += gnd

# Output filtering
cout = C_0805(value="10uF")
cout[1] += vout
cout[2] += gnd

ERC()
