from skidl import *

# Nets
vin   = Net("VIN")
vout  = Net("VOUT")
gnd   = Net("GND")
sw    = Net("SW")
fb    = Net("FB")
boot  = Net("BOOT")

# IC: TPS54302
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN left floating (NC)
u1[6] += boot         # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider
r1 = R_0805(value="30k")   # VOUT to FB
r2 = R_0805(value="10k")   # FB to GND

# Decoupling and bulk capacitors
c1 = C_0805(value="100nF") # VIN to GND (decoupling)
c3 = C_0805(value="10uF")  # VIN to GND (bulk)
c2 = C_0805(value="100nF") # BOOT to SW (bootstrap)
c4 = C_0805(value="10uF")  # VOUT to GND (output)

# Inductor
l1 = L_0805(value="10uH")  # SW to VOUT

# Connections
vout += r1[1]
r1[2] += fb
fb   += r2[1]
r2[2] += gnd

vin += c1[1]
c1[2] += gnd

vin += c3[1]
c3[2] += gnd

boot += c2[1]
c2[2] += sw

vout += c4[1]
c4[2] += gnd

sw += l1[1]
l1[2] += vout

ERC()
