from skidl import *

# Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
sw_net = Net("SW")
fb_net = Net("FB")
boot_net = Net("BOOT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ICs
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# TPS54302 connections
u1[1] += gnd          # GND
u1[2] += sw_net       # SW
u1[3] += vin12        # VIN
u1[4] += fb_net       # FB
u1[5] += NC           # EN (floating = enabled)
u1[6] += boot_net     # BOOT

# Buck inductor
l1 = L_0805(value="10uH")
l1[1] += sw_net
l1[2] += v3p3_dig

# Feedback divider
r1 = R_0805(value="47k")
r2 = R_0805(value="15k")
r1[1] += v3p3_dig
r1[2] += fb_net
r2[1] += fb_net
r2[2] += gnd

# Bootstrap capacitor
c2 = C_0805(value="100nF")
c2[1] += boot_net
c2[2] += sw_net

# Buck input capacitor
c3 = C_0805(value="10uF")
c3[1] += vin12
c3[2] += gnd

# Buck output capacitor
c4 = C_0805(value="10uF")
c4[1] += v3p3_dig
c4[2] += gnd

# TPS54302 decoupling
c1 = C_0805(value="100nF")
c1[1] += vin12
c1[2] += gnd

# TLV1117-33 connections
u2[1] += gnd          # ADJ/GND
u2[2] += v3p3_ana     # OUTPUT_1
u2[3] += vin12        # INPUT
u2[4] += v3p3_ana     # OUTPUT_2

# LDO decoupling
c5 = C_0805(value="100nF")
c5[1] += vin12
c5[2] += gnd

# LDO input capacitor
c7 = C_0805(value="10uF")
c7[1] += vin12
c7[2] += gnd

# LDO output capacitor
c6 = C_0805(value="10uF")
c6[1] += v3p3_ana
c6[2] += gnd

ERC()
