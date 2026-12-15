from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# IC: TPS54302 synchronous buck controller
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd   # GND
u1[2] += sw    # SW
u1[3] += vin   # VIN
u1[4] += fb    # FB
u1[5] += NC    # EN floating -> NC (defaults enabled)
u1[6] += boot  # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider: VOUT -> R1 -> FB -> R2 -> GND
# Vref = 0.8V, target 3.3V => R1/R2 = 3.125
# Using standard values: R1 = 30k, R2 = 10k => Vout = 3.2V (closest to 3.3V)
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Buck inductor: SW to VOUT
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += vout

# Input decoupling 100nF (required for IC)
c1 = C_0805(value="100nF")
c1[1] += vin
c1[2] += gnd

# Input bulk capacitor 10uF
c2 = C_0805(value="10uF")
c2[1] += vin
c2[2] += gnd

# Output capacitor 10uF
c3 = C_0805(value="10uF")
c3[1] += vout
c3[2] += gnd

# Output capacitor 100nF
c4 = C_0805(value="100nF")
c4[1] += vout
c4[2] += gnd

# Bootstrap capacitor 100nF between SW and BOOT
c5 = C_0805(value="100nF")
c5[1] += sw
c5[2] += boot

ERC()
