from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN (floating -> enabled)
u1[6] += boot         # BOOT

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Input decoupling (100nF between VIN and GND)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Input bulk capacitor
c2 = C_0805(value="100uF")
c2[1] += vin
c2[2] += gnd

# Output bulk capacitor
c3 = C_0805(value="100uF")
c3[1] += vout
c3[2] += gnd

# Output decoupling capacitor
c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

# Inductor
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Feedback divider top resistor (VOUT to FB)
r1 = R_0805(value="47k")
r1[1] += vout
r1[2] += fb

# Feedback divider bottom resistor (FB to GND)
r2 = R_0805(value="15k")
r2[1] += fb
r2[2] += gnd

# Bootstrap capacitor (BOOT to SW)
c5 = C_0805(value="100nF")
c5[1] += boot
c5[2] += sw

ERC()
