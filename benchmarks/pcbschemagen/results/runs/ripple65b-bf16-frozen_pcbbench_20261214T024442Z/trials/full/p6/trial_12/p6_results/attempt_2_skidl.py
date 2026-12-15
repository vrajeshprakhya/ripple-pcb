from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN (floating = enabled)
u1[6] += boot         # BOOT

# Inductor
l1 = L_0805(value="10uH")
sw += l1[1]
l1[2] += vout

# Feedback divider
r1 = R_0805(value="100k")
r2 = R_0805(value="33k")
vout += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# Input decoupling and bulk
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output bulk and decoupling
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

# Bootstrap capacitor
c5 = C_0805(value="100nF")
c5[1] += boot
c5[2] += sw

ERC()
