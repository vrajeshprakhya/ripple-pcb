from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# Part templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd      # GND
u1[2] += sw       # SW
u1[3] += vin      # VIN
u1[4] += fb       # FB
u1[5] += NC       # EN (floating defaults to enabled)
u1[6] += boot     # BOOT

# Input decoupling (100nF between VIN and GND)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Bootstrap capacitor (100nF between BOOT and SW)
c2 = C_0805(value="100nF")
c2[1] += boot
c2[2] += sw

# Inductor (10uH between SW and VOUT)
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Output capacitors
c3 = C_0805(value="100uF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

# Feedback divider (47k top, 15k bottom)
r1 = R_0805(value="47k")
r1[1] += fb
r1[2] += vout

r2 = R_0805(value="15k")
r2[1] += fb
r2[2] += gnd

ERC()
