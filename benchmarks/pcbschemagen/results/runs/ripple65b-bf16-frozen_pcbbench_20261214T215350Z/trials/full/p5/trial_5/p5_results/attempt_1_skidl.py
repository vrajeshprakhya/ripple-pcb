from skidl import *

# Nets
vin  = Net("VIN")    # 12 V input
vout = Net("VOUT")   # 3.3 V regulated output
vdd  = Net("VDD")    # 3.3 V rail (same as VOUT)
gnd  = Net("GND")

# LDO regulator
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin         # INPUT  = 12 V
u1[1] += gnd         # ADJ/GND = ground reference
u1[2] += vdd         # OUTPUT_1 = 3.3 V
u1[4] += vdd         # OUTPUT_2 = 3.3 V (tied to OUTPUT_1)

# Output node alias
vout += vdd

# Capacitor templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Input decoupling: 100 nF + 10 uF from VIN to GND
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output decoupling: 100 nF + 10 uF from VOUT to GND
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

ERC()
