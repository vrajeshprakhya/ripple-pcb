from skidl import *

vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd
u1[2] += sw
u1[3] += vin
u1[4] += fb
u1[5] += NC
u1[6] += boot

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="33k")
r2 = R_0805(value="10k")

vout += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
l1 = L_0805(value="4.7uH")
sw += l1[1]
l1[2] += vout

d1 = Part("test", "D", footprint="test:BAT165")
d1[2] += gnd
d1[1] += sw

C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += boot
c4[2] += sw

ERC()
