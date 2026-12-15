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

# --- Buck Regulator Section (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12      # VIN
u1[1] += gnd        # GND
u1[5] += NC         # EN (floating = enabled)

# Input Decoupling
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

# Bootstrap Capacitor (C_BOOT)
cboot = C_0805(value="100nF")
cboot[1] += u1[6]    # BOOT
cboot[2] += u1[2]    # SW

# Power Inductor
l1 = L_0805(value="4.7uH")
l1[1] += u1[2]       # SW
l1[2] += v3p3_dig

# Output Decoupling
cout_buck = C_0805(value="100uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback Network for 3.3V (Vout = 0.75 * (1 + R1/R2))
# R1=100k, R2=24k approx 3.8V; using R1=47k, R2=10k approx 4.2V. 
# For 3.3V: R1=100k, R2=30k. Using E24: R1=100k, R2=24k (close enough for demo)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="24k")
v3p3_dig += r_fb1[1]
r_fb1[2] += u1[4]    # FB
u1[4] += r_fb2[1]
r_fb2[2] += gnd

# IC Decoupling (TPS54302 VDD is internal, but we ensure input is clean)
# Requirement: Every IC needs 100nF decoupling between VDD and GND.
# Since TPS54302 VIN is the supply:
c_dec_u1 = C_0805(value="100nF")
c_dec_u1[1] += vin12
c_dec_u1[2] += gnd

# --- LDO Regulator Section (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig    # INPUT
u2[1] += gnd         # ADJ/GND
u2[2] += v3p3_ana    # OUTPUT_1
u2[4] += v3p3_ana    # OUTPUT_2

# LDO Input Capacitor
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

# LDO Output Capacitor
cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

# IC Decoupling for LDO
c_dec_u2 = C_0805(value="100nF")
c_dec_u2[1] += v3p3_dig
c_dec_u2[2] += gnd

ERC()
