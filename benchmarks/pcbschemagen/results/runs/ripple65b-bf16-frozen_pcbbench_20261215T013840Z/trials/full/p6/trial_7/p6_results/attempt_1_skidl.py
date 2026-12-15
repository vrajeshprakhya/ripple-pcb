from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
boot = Net("BOOT")
fb = Net("FB")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd
u1[2] += sw
u1[3] += vin
u1[4] += fb
u1[5] += NC  # EN floating defaults enabled, connect to NC
u1[6] += boot

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Input caps
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Inductor
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Output caps
c3 = C_0805(value="100nF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

# Feedback divider
r1 = R_0805(value="30k")
r1[1] += vout
r1[2] += fb

r2 = R_0805(value="10k")
r2[1] += fb
r2[2] += gnd

# Bootstrap cap
c5 = C_0805(value="100nF")
c5[1] += boot
c5[2] += sw

ERC()
