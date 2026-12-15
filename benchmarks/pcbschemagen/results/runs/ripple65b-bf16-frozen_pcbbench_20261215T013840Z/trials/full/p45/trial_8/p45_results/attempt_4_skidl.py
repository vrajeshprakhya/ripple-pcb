from skidl import *

# ---------- Nets ----------
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw_net    = Net("SW")
fb_net    = Net("FB")
boot_net  = Net("BOOT")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------- TPS54302 Buck Regulator ----------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw_net       # SW
u1[3] += vin12        # VIN
u1[4] += fb_net       # FB
u1[5] += NC           # EN (floating = enabled)
u1[6] += boot_net     # BOOT

# ---------- TLV1117-33 LDO ----------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd              # ADJ/GND
u2[2] += v3p3_ana         # OUTPUT_1
u2[3] += vin12            # INPUT
u2[4] += v3p3_ana         # OUTPUT_2

# ---------- Passives ----------
# Feedback divider (100k top, 33k bottom)
r1 = R_0805(value="100k")
r2 = R_0805(value="33k")

# Buck inductor
l1 = L_0805(value="10uH")

# Buck input: decoupling + bulk
c1 = C_0805(value="100nF")
c2 = C_0805(value="10uF")

# Buck output: decoupling + bulk
c3 = C_0805(value="100nF")
c4 = C_0805(value="10uF")

# Bootstrap capacitor (BOOT to SW)
c5 = C_0805(value="100nF")

# LDO input: decoupling + bulk
c6 = C_0805(value="100nF")
c7 = C_0805(value="10uF")

# LDO output: decoupling + bulk
c8 = C_0805(value="100nF")
c9 = C_0805(value="10uF")

# ---------- Connections ----------
# Feedback divider: V3P3_DIG -> R1 -> FB -> R2 -> GND
v3p3_dig += r1[1]
r1[2]     += fb_net
fb_net    += r2[1]
r2[2]     += gnd

# Buck inductor: SW -> L1 -> V3P3_DIG
sw_net  += l1[1]
l1[2]   += v3p3_dig

# Buck input caps
vin12 += c1[1]
c1[2] += gnd
vin12 += c2[1]
c2[2] += gnd

# Buck output caps
v3p3_dig += c3[1]
c3[2]    += gnd
v3p3_dig += c4[1]
c4[2]    += gnd

# Bootstrap cap: BOOT to SW
c5[1] += boot_net
c5[2] += sw_net

# LDO input caps
vin12 += c6[1]
c6[2] += gnd
vin12 += c7[1]
c7[2] += gnd

# LDO output caps
v3p3_ana += c8[1]
c8[2]    += gnd
v3p3_ana += c9[1]
c9[2]    += gnd

ERC()
