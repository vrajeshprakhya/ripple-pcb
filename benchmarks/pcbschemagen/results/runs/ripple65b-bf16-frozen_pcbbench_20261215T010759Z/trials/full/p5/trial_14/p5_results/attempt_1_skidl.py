from skidl import *

# ---- Nets ----
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# ---- Templates ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- IC: TLV1117-33 LDO ----
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[3] += vin        # INPUT  = 12 V
u1[1] += gnd        # ADJ/GND = ground reference
u1[2] += vout       # OUTPUT_1 = 3.3 V
u1[4] += vout       # OUTPUT_2 = 3.3 V (paralleled with pin 2)

# ---- Input decoupling: 100 nF between LDO INPUT (VIN) and GND ----
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# ---- Output decoupling: 100 nF between VOUT and GND ----
c2 = C_0805(value="100nF")
c2[1] += vout
c2[2] += gnd

# ---- Output bulk: 10 uF between VOUT and GND ----
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

ERC()
