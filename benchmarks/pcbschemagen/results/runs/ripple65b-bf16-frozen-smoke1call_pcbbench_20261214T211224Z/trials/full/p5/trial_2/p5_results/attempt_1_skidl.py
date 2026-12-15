from skidl import *

# Define nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# TLV1117-33 LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin      # INPUT
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[4] += vout     # OUTPUT_2

# Input decoupling capacitor: 100nF between VDD (pin 3) and GND (pin 1)
c1 = C_0805(value="100nF")
c1[1] += u1[3]
c1[2] += u1[1]

# Output decoupling capacitor: 100nF between VOUT and GND
c2 = C_0805(value="100nF")
c2[1] += vout
c2[2] += gnd

ERC()
