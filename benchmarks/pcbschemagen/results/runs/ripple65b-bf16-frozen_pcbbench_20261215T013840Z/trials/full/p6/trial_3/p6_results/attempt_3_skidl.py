from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# IC
u1 = Part("test", "TPS54302", footprint="test:TPS54302")

# Connect IC pins
u1[1] += gnd          # GND
u1[2] += Net("SW")    # Switch node
u1[3] += vin          # VIN
u1[4] += Net("FB")    # Feedback
u1[5] += NC           # EN floating -> enabled
u1[6] += Net("BOOT")  # Bootstrap

# Create switch node net
sw = Net("SW")
boot = Net("BOOT")
fb = Net("FB")

# Reconnect IC pins to named nets
u1[2] += sw
u1[4] += fb
u1[6] += boot

# Inductor between SW and VOUT
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Input capacitors: VIN to GND
c1 = C_0805(value="10uF")
c1[1] += vin
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vin
c2[2] += gnd

# Output capacitors: VOUT to GND
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

# Bootstrap capacitor: BOOT to SW
c5 = C_0805(value="100nF")
c5[1] += boot
c5[2] += sw

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
r1 = R_0805(value="47k")
r1[1] += vout
r1[2] += fb

r2 = R_0805(value="15k")
r2[1] += fb
r2[2] += gnd

ERC()
