from skidl import *

vin    = Net("VIN")
vsense = Net("VSENSE")
gnd    = Net("GND")

R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

r1 = R_0805(value="100k")
r2 = R_0805(value="47k")
r3 = R_0805(value="10k")
r4 = R_0805(value="10k")
r5 = R_0805(value="4.7k")
r6 = R_0805(value="10k")

c1 = C_0805(value="100nF")

vin    += r1[1]
r1[2]  += r2[1]
r2[2]  += r3[1]
r3[2]  += r4[1]
r4[2]  += r5[1]
r5[2]  += vsense

vsense += r6[1]
r6[2]  += gnd

c1[1] += vsense
c1[2] += gnd

ERC()
