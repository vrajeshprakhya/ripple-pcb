from skidl import *

# ---------------- Nets ----------------
vin12    = Net("VIN12")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
gnd      = Net("GND")
sw       = Net("SW")
fb       = Net("FB")
en       = Net("EN")
boot     = Net("BOOT")

# ---------------- Passive templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------------- TPS54302 buck regulator ----------------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin12      # VIN
u1[4] += fb         # FB
u1[5] += en         # EN
u1[6] += boot       # BOOT

# Buck inductor: SW -> V3P3_DIG
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += v3p3_dig

# Feedback divider: VOUT = 0.8V * (1 + R1/R2) = 3.31V with 47k/15k
r1 = R_0805(value="47k")
r2 = R_0805(value="15k")
v3p3_dig += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# EN divider: 12V * 47k/(100k+47k) = 3.84V > 1.30V threshold
r3 = R_0805(value="100k")
r4 = R_0805(value="47k")
vin12 += r3[1]
r3[2] += en
en += r4[1]
r4[2] += gnd

# Bootstrap capacitor: BOOT -> SW
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# Input capacitors (VIN12 -> GND)
c_in1 = C_0805(value="100nF")
c_in1[1] += vin12
c_in1[2] += gnd

c_in2 = C_0805(value="10uF")
c_in2[1] += vin12
c_in2[2] += gnd

# 100nF decoupling for TPS54302 (VIN pin 3 to GND pin 1)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vin12
c_dec1[2] += gnd

# Output capacitors (V3P3_DIG -> GND)
c_out1 = C_0805(value="100nF")
c_out1[1] += v3p3_dig
c_out1[2] += gnd

c_out2 = C_0805(value="10uF")
c_out2[1] += v3p3_dig
c_out2[2] += gnd

# ---------------- TLV1117-33 LDO ----------------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd           # ADJ/GND
u2[2] += v3p3_ana      # OUTPUT_1
u2[3] += v3p3_dig      # INPUT (from buck 3.3V)
u2[4] += v3p3_ana      # OUTPUT_2 (tied to OUTPUT_1)

# 100nF decoupling for TLV1117-33 (INPUT pin 3 to GND pin 1)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += v3p3_dig
c_ldo_in[2] += gnd

# LDO output capacitors (V3P3_ANA -> GND)
c_ldo_out1 = C_0805(value="100nF")
c_ldo_out1[1] += v3p3_ana
c_ldo_out1[2] += gnd

c_ldo_out2 = C_0805(value="10uF")
c_ldo_out2[1] += v3p3_ana
c_ldo_out2[2] += gnd

ERC()
