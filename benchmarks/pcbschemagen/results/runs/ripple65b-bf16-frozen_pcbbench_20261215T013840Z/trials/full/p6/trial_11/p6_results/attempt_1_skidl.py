from skidl import *

# Nets
vin = Net("VIN")
vout = Net("VOUT")
gnd = Net("GND")
sw = Net("SW")
fb = Net("FB")
boot = Net("BOOT")

# IC: TPS54302 buck regulator
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW
u1[3] += vin          # VIN
u1[4] += fb           # FB
u1[5] += NC           # EN left floating (defaults enabled)
u1[6] += boot         # BOOT

# Passive templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# Feedback divider: VOUT = 0.8V * (1 + R1/R2)
r1 = R_0805(value="16k")
r2 = R_0805(value="5.1k")
r1[1] += vout
r1[2] += fb
r2[1] += fb
r2[2] += gnd

# Input capacitors: bulk + decoupling
c_in = C_0805(value="10uF")
c_dec = C_0805(value="100nF")
c_in[1] += vin
c_in[2] += gnd
c_dec[1] += vin
c_dec[2] += gnd

# Output capacitor
c_out = C_0805(value="10uF")
c_out[1] += vout
c_out[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# Inductor
l1 = L_0805(value="4.7uH")
l1[1] += sw
l1[2] += vout

ERC()
