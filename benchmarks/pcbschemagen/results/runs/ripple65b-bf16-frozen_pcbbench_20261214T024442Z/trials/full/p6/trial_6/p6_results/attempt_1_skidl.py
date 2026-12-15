from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")
sw   = Net("SW")
fb   = Net("FB")
boot = Net("BOOT")

# Main IC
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

# Feedback divider (30k top, 10k bottom -> ~3.2V)
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Inductor (10uH)
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Decoupling capacitor (100nF) VIN to GND
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Input bulk capacitor (10uF)
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Bootstrap capacitor (100nF) BOOT to SW
c3 = C_0805(value="100nF")
c3[1] += boot
c3[2] += sw

# Output capacitors
c4 = C_0805(value="10uF")
c4[1] += vout
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vout
c5[2] += gnd

ERC()
