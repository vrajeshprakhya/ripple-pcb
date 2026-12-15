from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# IC: TLV1117-33 LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# Connect LDO pins
u1[3] += vin      # INPUT  -> 12V input
u1[1] += gnd      # ADJ/GND -> ground reference
u1[2] += vout     # OUTPUT_1 -> 3.3V rail
u1[4] += vout     # OUTPUT_2 -> 3.3V rail (paralleled with pin 2)

# Capacitor templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling: 100nF high-frequency + 10uF bulk
c1 = C_0805(value="100nF")
c4 = C_0805(value="10uF")

c1[1] += vin
c1[2] += gnd

c4[1] += vin
c4[2] += gnd

# Output decoupling: 100nF high-frequency + 10uF bulk
c2 = C_0805(value="100nF")
c3 = C_0805(value="10uF")

c2[1] += vout
c2[2] += gnd

c3[1] += vout
c3[2] += gnd

ERC()
