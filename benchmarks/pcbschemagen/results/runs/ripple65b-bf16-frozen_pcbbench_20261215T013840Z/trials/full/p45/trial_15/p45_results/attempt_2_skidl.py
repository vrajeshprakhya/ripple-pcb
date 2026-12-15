from skidl import *

# ---------- Nets ----------
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw        = Net("SW")
boot      = Net("BOOT")
fb        = Net("FB")

# ---------- Passives via TEMPLATE ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------- U1: TPS54302 Buck Regulator (12V -> 3.3V) ----------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd               # GND
u1[2] += sw                # SW
u1[3] += vin12             # VIN
u1[4] += fb                # FB
u1[5] += NC                # EN (floating = enabled)
u1[6] += boot              # BOOT

# Buck inductor: SW -> V3P3_DIG
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += v3p3_dig

# Bootstrap capacitor: BOOT -> SW
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# Feedback divider: V3P3_DIG -> R1 -> FB -> R2 -> GND  (30k / 10k ~ 3.2V)
r1 = R_0805(value="30k")
r2 = R_0805(value="10k")
v3p3_dig += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# Input decoupling at VIN
c_in = C_0805(value="100nF")
c_in[1] += vin12
c_in[2] += gnd

# U1 supply decoupling (100nF between VIN and GND)
c_u1 = C_0805(value="100nF")
c_u1[1] += u1[3]
c_u1[2] += u1[1]

# Digital rail bulk output cap
c_dig = C_0805(value="10uF")
c_dig[1] += v3p3_dig
c_dig[2] += gnd

# ---------- U2: TLV1117-33 LDO (3.3V digital -> 3.3V analog low-noise) ----------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd               # ADJ/GND
u2[2] += v3p3_ana          # OUTPUT_1
u2[3] += v3p3_dig          # INPUT
u2[4] += v3p3_ana          # OUTPUT_2 (tied to OUTPUT_1)

# LDO input decoupling (100nF between V3P3_DIG and GND)
c_u2 = C_0805(value="100nF")
c_u2[1] += u2[3]
c_u2[2] += gnd

# Analog rail bulk output cap
c_ana = C_0805(value="10uF")
c_ana[1] += v3p3_ana
c_ana[2] += gnd

ERC()
