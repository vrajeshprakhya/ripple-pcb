from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# LDO regulator (fixed 3.3V)
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT (VDD)
u1[4] += vout     # OUTPUT_2

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 100nF decoupling between VDD (pin 3) and GND (pin 1)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Bulk input capacitor
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Bulk output capacitor
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

# Output decoupling capacitor
c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

ERC()
