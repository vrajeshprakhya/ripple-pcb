from skidl import *

# Define Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Buck Regulator: TPS54302 ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[3] += vin12      # VIN
u1[5] += NC         # EN (Floating = Enabled)

# Input Filtering & Decoupling
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

cdec_buck = C_0805(value="100nF")
cdec_buck[1] += vin12
cdec_buck[2] += gnd

# Bootstrap Capacitor
cboot = C_0805(value="100nF")
cboot[1] += u1[6]    # BOOT
cboot[2] += u1[2]    # SW

# Power Inductor and Output Cap
l1 = L_0805(value="4.7uH")
l1[1] += u1[2]       # SW
l1[2] += v3p3_dig

cout_buck = C_0805(value="10uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback Divider for 3.3V
# Vout = Vref * (1 + R1/R2). If Vref=0.6V, R1=100k, R2=22k -> ~3.3V
rf1 = R_0805(value="100k")
rf2 = R_0805(value="22k")
v3p3_dig += rf1[1]
rf1[2] += u1[4]      # FB
u1[4] += rf2[1]
rf2[2] += gnd

# --- LDO Regulator: TLV1117-33 ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig    # INPUT
u2[1] += gnd         # ADJ/GND
u2[2] += v3p3_ana    # OUTPUT_1
u2[4] += v3p3_ana    # OUTPUT_2

# LDO Input Filtering & Decoupling
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

cdec_ldo = C_0805(value="100nF")
cdec_ldo[1] += v3p3_dig
cdec_ldo[2] += gnd

# LDO Output Filtering
cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

ERC()
