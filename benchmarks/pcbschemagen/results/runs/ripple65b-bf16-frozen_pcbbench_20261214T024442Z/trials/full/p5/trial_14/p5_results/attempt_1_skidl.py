from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# TLV1117-33 LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT
u1[4] += vout     # OUTPUT_2

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling (100nF between VDD and GND)
c1 = C_0805(value="100nF")
c1[1] += u1[3]
c1[2] += u1[1]

# Input bulk capacitor (10uF from VIN to GND)
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output capacitor (1uF from VOUT to GND)
c3 = C_0805(value="1uF")
c3[1] += vout
c3[2] += gnd

ERC()
