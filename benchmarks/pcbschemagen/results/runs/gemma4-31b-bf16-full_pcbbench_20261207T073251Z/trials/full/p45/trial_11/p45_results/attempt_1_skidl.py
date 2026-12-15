from skidl import *

# Nets
vin12 = Net("VIN12")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Buck Regulator: TPS54302 ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12    # VIN
u1[1] += gnd      # GND
u1[5] += NC       # EN (Floating = Enabled)

# Input Decoupling
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

# Bootstrap
cboot = C_0805(value="100nF")
cboot[1] += u1[6] # BOOT
cboot[2] += u1[2] # SW

# Power Stage
l1 = L_0805(value="4.7uH")
l1[1] += u1[2]    # SW
l1[2] += v3p3_dig

d1 = D_BAT165()
d1[2] += u1[2]    # Cathode to SW
d1[1] += gnd      # Anode to GND

cout_buck = C_0805(value="10uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback Network (Vout = Vref * (1 + R1/R2))
# For 3.3V, using approx 33k and 10k
rfb1 = R_0805(value="33k")
rfb2 = R_0805(value="10k")
v3p3_dig += rfb1[1]
rfb1[2] += u1[4]  # FB
u1[4] += rfb2[1]
rfb2[2] += gnd

# Decoupling for IC (100nF between VIN and GND)
u1_dec = C_0805(value="100nF")
u1_dec[1] += vin12
u1_dec[2] += gnd

# --- LDO Regulator: TLV1117-33 ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig # INPUT
u2[1] += gnd      # ADJ/GND
u2[2] += v3p3_ana # OUTPUT_1
u2[4] += v3p3_ana # OUTPUT_2

# LDO Input/Output Caps
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

# Decoupling for IC (100nF between INPUT and GND)
u2_dec = C_0805(value="100nF")
u2_dec[1] += v3p3_dig
u2_dec[2] += gnd

ERC()
