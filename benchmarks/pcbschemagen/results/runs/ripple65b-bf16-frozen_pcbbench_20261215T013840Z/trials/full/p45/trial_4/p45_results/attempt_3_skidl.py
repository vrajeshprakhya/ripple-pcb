from skidl import *

# ---------------- Nets ----------------
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw        = Net("SW")
fb        = Net("FB")
boot      = Net("BOOT")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------------- Buck regulator: TPS54302 ----------------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin12      # VIN
u1[4] += fb         # FB
u1[5] += NC         # EN floating -> enabled by default
u1[6] += boot       # BOOT

# Buck input caps (10uF + 100nF); 100nF also serves as IC decoupling
c1 = C_0805(value="10uF")
c1[1] += vin12
c1[2] += gnd
c2 = C_0805(value="100nF")
c2[1] += vin12
c2[2] += gnd

# Buck inductor
l1 = L_0805(value="15uH")
l1[1] += sw
l1[2] += v3p3_dig

# Buck output caps
c3 = C_0805(value="10uF")
c3[1] += v3p3_dig
c3[2] += gnd
c4 = C_0805(value="100nF")
c4[1] += v3p3_dig
c4[2] += gnd

# Bootstrap cap between BOOT and SW
c5 = C_0805(value="100nF")
c5[1] += boot
c5[2] += sw

# Feedback divider: Vout = 0.8 * (1 + R1/R2) ~= 3.22V
r1 = R_0805(value="100k")
r1[1] += v3p3_dig
r1[2] += fb
r2 = R_0805(value="33k")
r2[1] += fb
r2[2] += gnd

# ---------------- LDO: TLV1117-33 ----------------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[3] += vin12      # INPUT
u2[4] += v3p3_ana   # OUTPUT_2 (tab)

# LDO input caps (10uF + 100nF); 100nF also serves as IC decoupling
c6 = C_0805(value="10uF")
c6[1] += vin12
c6[2] += gnd
c7 = C_0805(value="100nF")
c7[1] += vin12
c7[2] += gnd

# LDO output caps
c8 = C_0805(value="10uF")
c8[1] += v3p3_ana
c8[2] += gnd
c9 = C_0805(value="100nF")
c9[1] += v3p3_ana
c9[2] += gnd

ERC()
