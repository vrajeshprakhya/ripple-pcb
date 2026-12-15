from skidl import *

# ---------- Nets ----------
vin12    = Net("VIN12")
gnd      = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
sw       = Net("SW")
boot     = Net("BOOT")
fb       = Net("FB")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------- Buck regulator: TPS54302 ----------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW  (switch node)
u1[3] += vin12      # VIN (12V)
u1[4] += fb         # FB  (feedback)
u1[5] += NC         # EN  (floating = enabled)
u1[6] += boot       # BOOT

# Buck inductor: SW -> V3P3_DIG
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += v3p3_dig

# Feedback divider: Vout = 0.8*(1+R1/R2) ~ 3.31V
r1 = R_0805(value="47k")   # FB -> GND
r2 = R_0805(value="15k")   # FB -> V3P3_DIG
r1[1] += fb
r1[2] += gnd
r2[1] += fb
r2[2] += v3p3_dig

# Bootstrap capacitor: BOOT <-> SW
c1 = C_0805(value="100nF")
c1[1] += boot
c1[2] += sw

# Input capacitors: VIN12 <-> GND
c2 = C_0805(value="100nF")
c2[1] += vin12
c2[2] += gnd
c3 = C_0805(value="100uF")
c3[1] += vin12
c3[2] += gnd

# Buck output capacitors: V3P3_DIG <-> GND
c4 = C_0805(value="100uF")
c4[1] += v3p3_dig
c4[2] += gnd
c5 = C_0805(value="100nF")
c5[1] += v3p3_dig
c5[2] += gnd

# ---------- LDO: TLV1117-33 ----------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[3] += v3p3_dig   # INPUT  (from buck 3.3V rail)
u2[4] += v3p3_ana   # OUTPUT_2 (parallel with OUTPUT_1)

# LDO input decoupling: V3P3_DIG <-> GND
c6 = C_0805(value="100nF")
c6[1] += v3p3_dig
c6[2] += gnd

# LDO output decoupling: V3P3_ANA <-> GND
c7 = C_0805(value="100nF")
c7[1] += v3p3_ana
c7[2] += gnd

ERC()
