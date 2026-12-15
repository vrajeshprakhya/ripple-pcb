from skidl import *

vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# LDO regulator: TLV1117-33
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd          # ADJ/GND
u1[2] += vout         # OUTPUT_1
u1[3] += vin          # INPUT
u1[4] += vout         # OUTPUT_2

# Capacitor template for multiple instances
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling capacitor (VIN to GND)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# LDO decoupling capacitor (between VDD pin 3 and GND pin 1)
c2 = C_0805(value="100nF")
c2[1] += u1[3]
c2[2] += u1[1]

# Output capacitor (VOUT to GND)
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

ERC()
