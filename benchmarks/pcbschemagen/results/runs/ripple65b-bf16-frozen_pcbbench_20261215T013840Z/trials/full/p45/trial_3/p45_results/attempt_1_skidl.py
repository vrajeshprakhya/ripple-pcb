from skidl import *

# ---------------- Nets ----------------
vin12     = Net("VIN12")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
gnd       = Net("GND")
sw        = Net("SW")
fb        = Net("FB")
boot      = Net("BOOT")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_1212 = Part("test", "L", TEMPLATE, footprint="test:L_1212")

# ---------------- Buck regulator: TPS54302 ----------------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW  -> inductor
u1[3] += vin12      # VIN
u1[4] += fb         # FB  -> feedback divider
u1[5] += NC         # EN  floating (defaults enabled)
u1[6] += boot       # BOOT -> bootstrap cap

# Buck input decoupling (100nF, VIN12 <-> GND)
c1 = C_0805(value="100nF")
c1[1] += vin12
c1[2] += gnd

# Bootstrap capacitor (100nF, BOOT <-> SW)
c2 = C_0805(value="100nF")
c2[1] += boot
c2[2] += sw

# Feedback divider: VFB = 3.3 * 10k / (30k + 10k) = 0.825V (~0.8V ref)
r1 = R_0805(value="30k")   # V3P3_DIG -> FB
r2 = R_0805(value="10k")   # FB -> GND
v3p3_dig += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# Buck inductor (10uH, SW <-> V3P3_DIG)
l1 = L_1212(value="10uH")
sw += l1[1]
l1[2] += v3p3_dig

# Buck output decoupling (100nF, V3P3_DIG <-> GND)
c3 = C_0805(value="100nF")
c3[1] += v3p3_dig
c3[2] += gnd

# ---------------- LDO: TLV1117-33 ----------------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[3] += v3p3_dig   # INPUT (from buck 3.3V rail)
u2[4] += v3p3_ana   # OUTPUT_2 (parallel output pin)

# LDO input decoupling (100nF, V3P3_DIG <-> GND)
c4 = C_0805(value="100nF")
c4[1] += v3p3_dig
c4[2] += gnd

# LDO output decoupling (100nF, V3P3_ANA <-> GND)
c5 = C_0805(value="100nF")
c5[1] += v3p3_ana
c5[2] += gnd

ERC()
