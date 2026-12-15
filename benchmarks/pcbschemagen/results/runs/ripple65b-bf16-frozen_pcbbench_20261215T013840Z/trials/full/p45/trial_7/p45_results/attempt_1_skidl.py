from skidl import *

# ============================================================
# Nets
# ============================================================
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw        = Net("SW")
fb        = Net("FB")
en        = Net("EN")
boot      = Net("BOOT")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# ICs
# ============================================================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# ============================================================
# TPS54302 (Buck: 12V -> 3.3V digital rail)
# ============================================================
u1[1] += gnd        # GND
u1[2] += sw         # SW  -> inductor
u1[3] += vin12      # VIN
u1[4] += fb         # FB  -> feedback divider
u1[5] += en         # EN  -> enable divider
u1[6] += boot       # BOOT

# Feedback divider: Vout = 0.8 * (1 + 75k/24k) = 3.30 V
r1 = R_0805(value="75k")
r2 = R_0805(value="24k")
v3p3_dig += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# EN divider: 12V * 47k/(100k+47k) = 3.84 V  (> 1.30 V threshold)
r3 = R_0805(value="100k")
r4 = R_0805(value="47k")
vin12 += r3[1]
r3[2] += en
en += r4[1]
r4[2] += gnd

# Buck inductor: SW -> L -> V3P3_DIG
l1 = L_0805()
sw += l1[1]
l1[2] += v3p3_dig

# Bootstrap capacitor: BOOT -> SW
c1 = C_0805(value="100nF")
boot += c1[1]
c1[2] += sw

# ============================================================
# TLV1117-33 (LDO: 12V -> 3.3V low-noise analog rail)
# ============================================================
u2[1] += gnd          # ADJ/GND
u2[2] += v3p3_ana     # OUTPUT_1
u2[3] += vin12        # INPUT (12V, has enough headroom for 3.3V out)
u2[4] += v3p3_ana     # OUTPUT_2 (paralleled with OUTPUT_1)

# ============================================================
# Decoupling: 100nF on every IC supply pin
# ============================================================
# TPS54302 VIN decoupling
c2 = C_0805(value="100nF")
vin12 += c2[1]
c2[2] += gnd

# TLV1117-33 INPUT decoupling (shared VIN12 rail)
c3 = C_0805(value="100nF")
vin12 += c3[1]
c3[2] += gnd

# TLV1117-33 OUTPUT decoupling
c4 = C_0805(value="100nF")
v3p3_ana += c4[1]
c4[2] += gnd

# ============================================================
# Bulk / transient capacitors
# ============================================================
c5 = C_0805(value="10uF")
vin12 += c5[1]
c5[2] += gnd

c6 = C_0805(value="10uF")
v3p3_dig += c6[1]
c6[2] += gnd

c7 = C_0805(value="10uF")
v3p3_ana += c7[1]
c7[2] += gnd

ERC()
