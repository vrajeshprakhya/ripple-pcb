from skidl import *

# Nets
vin  = Net("VIN")
vout = Net("VOUT")
gnd  = Net("GND")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Components
r1 = R_0805(value="30k")   # feedback top
r2 = R_0805(value="10k")   # feedback bottom
l1 = L_0805(value="10uH")  # buck inductor
c1 = C_0805(value="100nF") # VIN decoupling
c2 = C_0805(value="100nF") # bootstrap
c3 = C_0805(value="10uF")  # input bulk
c4 = C_0805(value="10uF")  # output bulk
c5 = C_0805(value="100nF") # output ceramic

# IC connections
u1[1] += gnd          # GND
u1[2] += l1[1]        # SW to inductor
u1[3] += vin          # VIN
u1[4] += r1[2]        # FB to R1
u1[5] += NC           # EN floating (defaults enabled)
u1[6] += c2[1]        # BOOT to bootstrap cap

# Inductor to VOUT
l1[2] += vout

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
vout += r1[1]
r1[2] += u1[4]
u1[4] += r2[1]
r2[2] += gnd

# Bootstrap capacitor: BOOT to SW
c2[2] += u1[2]

# VIN decoupling and bulk
c1[1] += vin
c1[2] += gnd
c3[1] += vin
c3[2] += gnd

# Output filtering
c4[1] += vout
c4[2] += gnd
c5[1] += vout
c5[2] += gnd

ERC()
