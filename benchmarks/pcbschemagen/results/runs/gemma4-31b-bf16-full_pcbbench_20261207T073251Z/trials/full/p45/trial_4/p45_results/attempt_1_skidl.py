from skidl import *

# Define Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Buck Regulator (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12    # VIN
u1[1] += gnd      # GND
u1[5] += NC       # EN (Floating = Enabled)

# Input Decoupling
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

# IC Decoupling (100nF)
u1_dec = C_0805(value="100nF")
u1_dec[1] += vin12
u1_dec[2] += gnd

# Bootstrap Capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u1[6] # BOOT
c_boot[2] += u1[2] # SW

# Power Path (SW -> L -> VOUT)
l1 = L_0805(value="4.7uH")
u1[2] += l1[1]
l1[2] += v3p3_dig

# Catch Diode
d1 = D_BAT165()
d1[1] += gnd      # Anode
d1[2] += u1[2]    # Cathode (SW)

# Output Capacitor
cout_buck = C_0805(value="100uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback Network
r_fb1 = R_0805(value="47k")
r_fb2 = R_0805(value="10k")
v3p3_dig += r_fb1[1]
r_fb1[2] += u1[4]  # FB
u1[4] += r_fb2[1]
r_fb2[2] += gnd

# --- LDO Regulator (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig  # INPUT
u2[1] += gnd       # ADJ/GND
u2[2] += v3p3_ana  # OUTPUT_1
u2[4] += v3p3_ana  # OUTPUT_2

# LDO Input Decoupling
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

# LDO IC Decoupling (100nF)
u2_dec = C_0805(value="100nF")
u2_dec[1] += v3p3_dig
u2_dec[2] += gnd

# LDO Output Capacitor
cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

ERC()
