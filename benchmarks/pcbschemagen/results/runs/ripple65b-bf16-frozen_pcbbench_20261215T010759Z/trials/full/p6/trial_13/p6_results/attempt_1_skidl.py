from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd      # GND
u1[2] += sw       # SW
u1[3] += vin      # VIN
u1[4] += fb       # FB
u1[5] += NC       # EN floating -> NC
u1[6] += boot     # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider: VOUT -> r1 -> fb -> r2 -> GND
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
vout += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# Inductor: SW -> l1 -> VOUT
l1 = L_0805(value="10uH")
sw += l1[1]
l1[2] += vout

# Input decoupling and bulk caps: VIN to GND
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output cap: VOUT to GND
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

# Bootstrap cap: BOOT to SW
c4 = C_0805(value="100nF")
c4[1] += boot
c4[2] += sw

ERC()
