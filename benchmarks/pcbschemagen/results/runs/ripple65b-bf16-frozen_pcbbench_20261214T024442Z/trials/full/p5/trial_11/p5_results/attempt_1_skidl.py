from skidl import *

vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# LDO regulator: TLV1117-33 (fixed 3.3 V)
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd      # ADJ/GND
u1[2] += vout     # OUTPUT_1
u1[3] += vin      # INPUT
u1[4] += vout     # OUTPUT_2

# Capacitor template for 0805 SMD capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# 100 nF input decoupling capacitor (between VDD/INPUT and GND)
c1 = C_0805(value="100nF")
c1[1] += u1[3]
c1[2] += u1[1]

# 10 uF output bulk capacitor (between VOUT and GND)
c2 = C_0805(value="10uF")
c2[1] += vout
c2[2] += gnd

ERC()
