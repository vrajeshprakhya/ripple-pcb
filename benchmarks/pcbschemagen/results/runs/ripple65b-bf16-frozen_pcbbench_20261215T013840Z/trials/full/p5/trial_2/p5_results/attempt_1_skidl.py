from skidl import *

# Define nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# Instantiate the LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd   # ADJ/GND
u1[2] += vout  # OUTPUT_1
u1[3] += vin   # INPUT
u1[4] += vout  # OUTPUT_2 (parallel with OUTPUT_1)

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling capacitor (100nF)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Input bulk capacitor (10uF)
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output decoupling capacitor (100nF)
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

# Output bulk capacitor (10uF)
c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

ERC()
