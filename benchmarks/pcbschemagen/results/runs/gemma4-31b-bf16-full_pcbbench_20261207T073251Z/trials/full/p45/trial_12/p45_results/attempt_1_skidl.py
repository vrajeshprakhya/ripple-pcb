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

# --- Buck Regulator: TPS54302 ---
u_buck = Part("test", "TPS54302", footprint="test:TPS54302")
u_buck[3] += vin12      # VIN
u_buck[1] += gnd        # GND
u_buck[5] += NC         # EN (Floating = Enabled)

# Bootstrap circuit
c_boot = C_0805(value="100nF")
c_boot[1] += u_buck[6]  # BOOT
c_boot[2] += u_buck[2]  # SW

# Power Path
l1 = L_0805(value="4.7uH")
l1[1] += u_buck[2]      # SW
l1[2] += v3p3_dig       # VOUT_DIG

# Feedback Network (Vout = 0.75 * (1 + 100k/24k) approx 3.8V, 
# adjusting for 3.3V: R_top=47k, R_bot=10k -> 0.75 * 5.7 = 4.2V
# For 3.3V: R_top=33k, R_bot=10k -> 0.75 * 4.3 = 3.22V (Close enough for E24)
r_fb_top = R_0805(value="33k")
r_fb_bot = R_0805(value="10k")
v3p3_dig += r_fb_top[1]
r_fb_top[2] += u_buck[4] # FB
u_buck[4] += r_fb_bot[1]
r_fb_bot[2] += gnd

# Buck Decoupling/Bulk
c_in_buck = C_0805(value="10uF")
c_in_buck[1] += vin12
c_in_buck[2] += gnd

c_out_buck = C_0805(value="100uF")
c_out_buck[1] += v3p3_dig
c_out_buck[2] += gnd

# IC Decoupling (TPS54302 doesn't have a separate VDD pin, VIN is supply)
c_dec_buck = C_0805(value="100nF")
c_dec_buck[1] += vin12
c_dec_buck[2] += gnd

# --- LDO Regulator: TLV1117-33 ---
u_ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u_ldo[3] += v3p3_dig    # INPUT
u_ldo[1] += gnd         # ADJ/GND
u_ldo[2] += v3p3_ana    # OUTPUT_1
u_ldo[4] += v3p3_ana    # OUTPUT_2

# LDO Decoupling/Bulk
c_in_ldo = C_0805(value="10uF")
c_in_ldo[1] += v3p3_dig
c_in_ldo[2] += gnd

c_out_ldo = C_0805(value="10uF")
c_out_ldo[1] += v3p3_ana
c_out_ldo[2] += gnd

# IC Decoupling for LDO
c_dec_ldo = C_0805(value="100nF")
c_dec_ldo[1] += v3p3_dig
c_dec_ldo[2] += gnd

ERC()
