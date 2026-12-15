from skidl import *

# Define nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# Instantiate IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN (floating = enabled)
u1[6] += boot         # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Decoupling capacitor for IC (VIN to GND)
c1 = C_0805(value="100nF")
c1[1] += u1[3]        # VIN
c1[2] += u1[1]        # GND

# Input capacitor
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output capacitor
c3 = C_0805(value="100uF")
c3[1] += vout
c3[2] += gnd

# Inductor
l1 = L_0805(value="10uH")
u1[2] += l1[1]        # SW to inductor
l1[2] += vout         # inductor to VOUT

# Feedback divider
r1 = R_0805(value="33k")   # FB to GND
r2 = R_0805(value="10k")   # VOUT to FB
u1[4] += r1[1]
r1[2] += gnd
vout  += r2[1]
r2[2] += u1[4]

# Bootstrap capacitor
c4 = C_0805(value="100nF")
u1[6] += c4[1]        # BOOT
c4[2] += u1[2]        # SW

ERC()
