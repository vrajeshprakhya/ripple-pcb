from skidl import *

# Define Nets
vin12 = Net("VIN12")
gnd = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
sw_node = Net("SW_NODE")
boot_node = Net("BOOT_NODE")
fb_node = Net("FB_NODE")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Buck Regulator: TPS54302 ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12      # VIN
u1[1] += gnd        # GND
u1[2] += sw_node    # SW
u1[4] += fb_node    # FB
u1[5] += NC         # EN (floating = enabled)
u1[6] += boot_node  # BOOT

# Buck Passives
cin = C_0805(value="10uF")
cin[1] += vin12
cin[2] += gnd

cboot = C_0805(value="100nF")
cboot[1] += boot_node
cboot[2] += sw_node

l1 = L_0805(value="4.7uH")
l1[1] += sw_node
l1[2] += v3p3_dig

cout_dig = C_0805(value="10uF")
cout_dig[1] += v3p3_dig
cout_dig[2] += gnd

# Feedback network for 3.3V
r_fb_top = R_0805(value="100k")
r_fb_bot = R_0805(value="47k")
r_fb_top[1] += v3p3_dig
r_fb_top[2] += fb_node
fb_node += r_fb_bot[1]
r_fb_bot[2] += gnd

# Schottky Diode for Buck
d1 = Part("test", "D", footprint="test:BAT165")
d1[2] += sw_node    # Cathode
d1[1] += gnd        # Anode

# Decoupling for IC VDD (TPS54302 internal)
c_dec_u1 = C_0805(value="100nF")
c_dec_u1[1] += vin12
c_dec_u1[2] += gnd

# --- LDO Regulator: TLV1117-33 ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig   # INPUT
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[4] += v3p3_ana   # OUTPUT_2

# LDO Passives
cin_ldo = C_0805(value="1uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

cout_ana = C_0805(value="10uF")
cout_ana[1] += v3p3_ana
cout_ana[2] += gnd

# Decoupling for IC VDD
c_dec_u2 = C_0805(value="100nF")
c_dec_u2[1] += v3p3_dig
c_dec_u2[2] += gnd

ERC()
