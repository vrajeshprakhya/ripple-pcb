from skidl import *

# Define nets
vin12 = Net("VIN12")
gnd = Net("GND")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
sw_node = Net("SW_NODE")
fb_node = Net("FB_NODE")
boot_node = Net("BOOT_NODE")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# --- Buck Regulator Section (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12    # VIN
u1[1] += gnd      # GND
u1[2] += sw_node  # SW
u1[4] += fb_node  # FB
u1[5] += NC       # EN (Floating = Enabled)
u1[6] += boot_node # BOOT

# Input filter
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += boot_node
c_boot[2] += sw_node

# Power inductor
l1 = L_0805(value="4.7uH")
l1[1] += sw_node
l1[2] += v3p3_dig

# Output filter
cout_buck = C_0805(value="100uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback divider (Set for ~3.3V)
# Vout = 0.75 * (1 + 33k/10k) = 3.225V
r_top = R_0805(value="33k")
r_bottom = R_0805(value="10k")
r_top[1] += v3p3_dig
r_top[2] += fb_node
r_bottom[1] += fb_node
r_bottom[2] += gnd

# Decoupling for IC (though TPS54302 uses VIN, we add 100nF as per global rule)
c_dec_u1 = C_0805(value="100nF")
c_dec_u1[1] += vin12
c_dec_u1[2] += gnd

# --- LDO Regulator Section (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig  # INPUT
u2[1] += gnd       # ADJ/GND
u2[2] += v3p3_ana  # OUTPUT_1
u2[4] += v3p3_ana  # OUTPUT_2

# LDO Input filter
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

# LDO Output filter
cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

# Decoupling for IC
c_dec_u2 = C_0805(value="100nF")
c_dec_u2[1] += v3p3_dig
c_dec_u2[2] += gnd

ERC()
