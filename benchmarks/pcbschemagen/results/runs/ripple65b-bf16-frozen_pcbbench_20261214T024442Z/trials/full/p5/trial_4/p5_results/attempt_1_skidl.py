from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# TLV1117-33 LDO regulator (fixed 3.3V)
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin      # INPUT  (12V)
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1 (3.3V)
u1[4] += vout     # OUTPUT_2 (3.3V)

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling capacitor: 100nF between VIN and GND
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Output capacitor: 10uF between VOUT and GND
c2 = C_0805(value="10uF")
c2[1] += vout
c2[2] += gnd

ERC()
