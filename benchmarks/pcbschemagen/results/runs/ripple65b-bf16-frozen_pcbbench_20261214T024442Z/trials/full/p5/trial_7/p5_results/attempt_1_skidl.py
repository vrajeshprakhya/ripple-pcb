from skidl import *

vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd
u1[2] += vout
u1[3] += vin
u1[4] += vout

c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vout
c2[2] += gnd

c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

ERC()
