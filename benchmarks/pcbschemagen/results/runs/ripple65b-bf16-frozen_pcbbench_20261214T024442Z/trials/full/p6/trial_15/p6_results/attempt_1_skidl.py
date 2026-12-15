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
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_D = Part("test", "D", TEMPLATE, footprint="test:D_SOD123")

r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
l1 = L_0805(value="10uH")
d1 = D_D()
c1 = C_0805(value="100nF")  # bootstrap
c2 = C_0805(value="10uF")   # input
c3 = C_0805(value="10uF")   # output
c4 = C_0805(value="100nF")  # decoupling

# Feedback divider
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Inductor
l1[1] += vin
l1[2] += sw

# Catch diode (anode to SW, cathode to GND)
d1[1] += sw
d1[2] += gnd

# Bootstrap capacitor
c1[1] += boot
c1[2] += sw

# Input capacitor
c2[1] += vin
c2[2] += gnd

# Output capacitor
c3[1] += vout
c3[2] += gnd

# Decoupling capacitor
c4[1] += vin
c4[2] += gnd

ERC()
