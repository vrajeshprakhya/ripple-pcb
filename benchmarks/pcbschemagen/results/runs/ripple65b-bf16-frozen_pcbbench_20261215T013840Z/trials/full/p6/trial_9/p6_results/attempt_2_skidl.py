from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")

# IC: TPS54302
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd       # GND
u1[2] += sw        # SW
u1[3] += vin       # VIN
u1[4] += Net("FB") # FB (connected to divider)
u1[5] += NC        # EN floating -> NC
u1[6] += Net("BOOT") # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
vout += r1[1]
r1[2] += u1[4]
u1[4] += r2[1]
r2[2] += gnd

# Inductor: SW -> L1 -> VOUT
l1 = L_0805(value="4.7uH")
sw += l1[1]
l1[2] += vout

# Decoupling capacitor: VIN to GND (100nF)
c1 = C_0805(value="100nF")
vin += c1[1]
c1[2] += gnd

# Input bulk capacitor: VIN to GND (10uF)
c2 = C_0805(value="10uF")
vin += c2[1]
c2[2] += gnd

# Output capacitor: VOUT to GND (10uF)
c3 = C_0805(value="10uF")
vout += c3[1]
c3[2] += gnd

# Bootstrap capacitor: BOOT to SW (100nF)
c4 = C_0805(value="100nF")
u1[6] += c4[1]
c4[2] += sw

ERC()
