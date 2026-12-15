from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
boot  = Net("BOOT")
fb    = Net("FB")

# TPS54302 buck regulator
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin        # VIN
u1[4] += fb         # FB
u1[5] += NC         # EN (floating defaults enabled)
u1[6] += boot       # BOOT

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
r1 = R_0805(value="100k")
r2 = R_0805(value="33k")
vout += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# Inductor between SW and VOUT
l1 = L_0805(value="10uH")
sw += l1[1]
l1[2] += vout

# Bootstrap capacitor between BOOT and SW
c3 = C_0805(value="100nF")
boot += c3[1]
c3[2] += sw

# Input decoupling capacitor (100nF) between VIN and GND
c1 = C_0805(value="100nF")
vin += c1[1]
c1[2] += gnd

# Input bulk capacitor (10uF) between VIN and GND
c2 = C_0805(value="10uF")
vin += c2[1]
c2[2] += gnd

# Output capacitor (10uF) between VOUT and GND
c4 = C_0805(value="10uF")
vout += c4[1]
c4[2] += gnd

ERC()
