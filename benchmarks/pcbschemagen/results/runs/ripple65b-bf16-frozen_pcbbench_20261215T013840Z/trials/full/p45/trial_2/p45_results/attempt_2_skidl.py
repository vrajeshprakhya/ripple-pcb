from skidl import *

# Nets
vin12    = Net("VIN12")
gnd      = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
sw       = Net("SW")
fb       = Net("FB")
boot     = Net("BOOT")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Stage 1: Buck Regulator (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW (switch node)
u1[3] += vin12        # VIN (12V input)
u1[4] += fb           # FB (feedback)
u1[5] += NC           # EN floating -> enabled by default
u1[6] += boot         # BOOT

# Buck inductor: SW -> V3P3_DIG
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += v3p3_dig

# Feedback divider: FB -> R1 -> V3P3_DIG ; R2 -> GND
r1 = R_0805(value="100k")
r2 = R_0805(value="33k")
r1[1] += fb
r1[2] += v3p3_dig
r2[1] += fb
r2[2] += gnd

# Bootstrap capacitor: BOOT <-> SW
c3 = C_0805(value="100nF")
c3[1] += boot
c3[2] += sw

# Input capacitor / decoupling for U1: VIN12 <-> GND
c1 = C_0805(value="100nF")
c1[1] += vin12
c1[2] += gnd

# Buck output capacitor: V3P3_DIG <-> GND
c2 = C_0805(value="100nF")
c2[1] += v3p3_dig
c2[2] += gnd

# --- Stage 2: LDO Regulator (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd          # ADJ/GND
u2[2] += v3p3_ana     # OUTPUT_1
u2[3] += v3p3_dig     # INPUT (3.3V from buck)
u2[4] += v3p3_ana     # OUTPUT_2 (tied to OUTPUT_1)

# LDO input capacitor / decoupling for U2: V3P3_DIG <-> GND
c4 = C_0805(value="100nF")
c4[1] += v3p3_dig
c4[2] += gnd

# LDO output capacitor: V3P3_ANA <-> GND
c5 = C_0805(value="100nF")
c5[1] += v3p3_ana
c5[2] += gnd

ERC()
