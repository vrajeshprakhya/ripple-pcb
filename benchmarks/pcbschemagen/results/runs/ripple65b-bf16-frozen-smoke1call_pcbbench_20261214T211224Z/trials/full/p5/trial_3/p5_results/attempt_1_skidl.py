from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # GND / ADJ
u1[2] += vout     # Output 1
u1[3] += vin      # Input (VDD)
u1[4] += vout     # Output 2 (parallel to Output 1)

# Capacitor template
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling capacitor (100 nF between VIN and GND)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Output decoupling capacitor (100 nF between VOUT and GND)
c2 = C_0805(value="100nF")
c2[1] += vout
c2[2] += gnd

ERC()
