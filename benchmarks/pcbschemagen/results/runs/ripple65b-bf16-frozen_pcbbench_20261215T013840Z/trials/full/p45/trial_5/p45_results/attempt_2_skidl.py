from skidl import *

# ---------- Nets ----------
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw        = Net("SW")
fb        = Net("FB")
boot      = Net("BOOT")

# ---------- Templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------- ICs ----------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")

# ---------- Passives ----------
r1 = R_0805(value="15k")     # FB top resistor
r2 = R_0805(value="4.7k")    # FB bottom resistor
c1 = C_0805(value="10uF")    # Buck input bulk
c2 = C_0805(value="10uF")    # LDO input bulk
c3 = C_0805(value="10uF")    # Buck output bulk
c4 = C_0805(value="10uF")    # LDO output bulk
c5 = C_0805(value="100nF")   # Bootstrap cap (SW <-> BOOT)
c6 = C_0805(value="100nF")   # TPS54302 decoupling (VIN <-> GND)
c7 = C_0805(value="100nF")   # TLV1117 decoupling (VIN <-> GND)
l1 = L_0805(value="2.2uH")   # Buck inductor

# ---------- TPS54302 (u1) ----------
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin12      # VIN
u1[4] += fb         # FB
u1[5] += NC         # EN floating -> enabled
u1[6] += boot       # BOOT

# ---------- TLV1117-33 (u2) ----------
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[3] += vin12      # INPUT
u2[4] += v3p3_ana   # OUTPUT_2

# ---------- Buck inductor: SW -> V3P3_DIG ----------
l1[1] += sw
l1[2] += v3p3_dig

# ---------- Feedback divider: V3P3_DIG -> R1 -> FB -> R2 -> GND ----------
v3p3_dig += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# ---------- Bootstrap capacitor: SW <-> BOOT ----------
sw += c5[1]
c5[2] += boot

# ---------- Input bulk capacitors ----------
vin12 += c1[1]
c1[2] += gnd
vin12 += c2[1]
c2[2] += gnd

# ---------- Output bulk capacitors ----------
v3p3_dig += c3[1]
c3[2] += gnd
v3p3_ana += c4[1]
c4[2] += gnd

# ---------- IC decoupling capacitors (VDD <-> GND) ----------
vin12 += c6[1]
c6[2] += gnd
vin12 += c7[1]
c7[2] += gnd

ERC()
