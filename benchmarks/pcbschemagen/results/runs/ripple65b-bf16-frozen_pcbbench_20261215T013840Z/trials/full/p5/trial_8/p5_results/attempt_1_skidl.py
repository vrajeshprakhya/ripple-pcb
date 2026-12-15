from skidl import *

vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd
u1[2] += vout
u1[3] += vin
u1[4] += vout

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="10uF")
c3 = C_0805(value="10uF")

c1[1] += u1[3]
c1[2] += u1[1]

c2[1] += vin
c2[2] += gnd

c3[1] += vout
c3[2] += gnd

ERC()
