from skidl import *

# Define nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# IC: TPS54302 buck regulator
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd      # GND
u1[2] += sw       # SW
u1[3] += vin      # VIN
u1[4] += fb       # FB
u1[5] += NC       # EN (floating defaults enabled)
u1[6] += boot     # BOOT

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Input decoupling and bulk caps
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Bootstrap cap
c3 = C_0805(value="100nF")
c3[1] += boot
c3[2] += sw

# Inductor
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Output caps
c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

c5 = C_0805(value="100uF")
c5[1] += vout
c5[2] += gnd

# Feedback divider: VOUT = 0.8 * (1 + R1/R2) = 0.8 * (1 + 30k/10k) = 3.2V
r1 = R_0805(value="30k")
r1[1] += vout
r1[2] += fb

r2 = R_0805(value="10k")
r2[1] += fb
r2[2] += gnd

ERC()
