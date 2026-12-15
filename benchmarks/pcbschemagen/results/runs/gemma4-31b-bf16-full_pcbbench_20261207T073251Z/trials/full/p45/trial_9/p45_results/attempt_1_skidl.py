from skidl import *

# Nets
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
u1[3] += vin12        # VIN
u1[1] += gnd          # GND
u1[5] += NC           # EN (Floating = Enabled)

# Buck Power Path
l1 = L_0805(value="4.7uH")
d1 = D_BAT165()
u1[2] += l1[1]        # SW -> Inductor
l1[2] += v3p3_dig     # Inductor -> VOUT_DIG
d1[2] += u1[2]        # Cathode to SW
d1[1] += gnd          # Anode to GND

# Bootstrap
c_boot = C_0805(value="100nF")
u1[6] += c_boot[1]    # BOOT
c_boot[2] += u1[2]    # BOOT cap to SW

# Feedback Divider for 3.3V
r_fb_top = R_0805(value="47k")
r_fb_bot = R_0805(value="10k")
v3p3_dig += r_fb_top[1]
r_fb_top[2] += u1[4]  # FB
u1[4] += r_fb_bot[1]
r_fb_bot[2] += gnd

# Buck Decoupling and Filtering
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

cout_buck = C_0805(value="100uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# IC Decoupling (100nF between VDD/VIN and GND)
c_dec_u1 = C_0805(value="100nF")
c_dec_u1[1] += vin12
c_dec_u1[2] += gnd

# --- LDO Regulator (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig     # INPUT
u2[1] += gnd          # ADJ/GND
u2[2] += v3p3_ana     # OUTPUT_1
u2[4] += v3p3_ana     # OUTPUT_2

# LDO Decoupling and Filtering
cin_ldo = C_0805(value="100nF") # Decoupling for IC
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

ERC()
