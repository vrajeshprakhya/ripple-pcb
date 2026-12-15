from skidl import *

# Define nets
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
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Buck Regulator (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12      # VIN
u1[1] += gnd        # GND
u1[2] += sw_node    # SW
u1[4] += fb_node    # FB
u1[5] += NC         # EN (Floating = Enabled)
u1[6] += boot_node  # BOOT

# Buck Input Filter & Decoupling
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

cdec_buck = C_0805(value="100nF")
cdec_buck[1] += vin12
cdec_buck[2] += gnd

# Bootstrap Capacitor
cboot = C_0805(value="100nF")
cboot[1] += boot_node
cboot[2] += sw_node

# Power Stage
l1 = L_0805(value="4.7uH")
l1[1] += sw_node
l1[2] += v3p3_dig

d1 = D_BAT165()
d1[2] += sw_node    # Cathode to SW
d1[1] += gnd        # Anode to GND

cout_buck = C_0805(value="10uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback Network (Vout = 0.75 * (1 + 100k/22k) approx 3.3V)
r1 = R_0805(value="100k")
r2 = R_0805(value="22k")
r1[1] += v3p3_dig
r1[2] += fb_node
r2[1] += fb_node
r2[2] += gnd

# --- LDO Regulator (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig   # INPUT
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[4] += v3p3_ana   # OUTPUT_2

# LDO Input Filter & Decoupling
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

cdec_ldo = C_0805(value="100nF")
cdec_ldo[1] += v3p3_dig
cdec_ldo[2] += gnd

# LDO Output Filter
cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

ERC()
