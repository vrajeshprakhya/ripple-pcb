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

# --- Buck Regulator Section (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12      # VIN
u1[1] += gnd        # GND
u1[5] += NC         # EN (Floating = Enabled)

# Decoupling for TPS54302
c_in_bulk = C_0805(value="10uF")
c_in_bulk[1] += vin12
c_in_bulk[2] += gnd

c_in_dec = C_0805(value="100nF")
c_in_dec[1] += vin12
c_in_dec[2] += gnd

# Bootstrap capacitor
c_boot = C_0805(value="100nF")
c_boot[1] += u1[6]  # BOOT
c_boot[2] += gnd

# Power Path: SW -> L -> VOUT
l1 = L_0805(value="4.7uH")
u1[2] += l1[1]       # SW to Inductor
l1[2] += v3p3_dig    # Inductor to V3P3_DIG

# Catch Diode
d1 = D_BAT165()
d1[2] += u1[2]       # Cathode to SW
d1[1] += gnd         # Anode to GND

# Output Filter
c_out_dig = C_0805(value="10uF")
c_out_dig[1] += v3p3_dig
c_out_dig[2] += gnd

# Feedback Network (Vout = 0.75 * (1 + R1/R2))
# R1=33k, R2=10k => Vout approx 3.22V (closest E24)
r_fb_top = R_0805(value="33k")
r_fb_bot = R_0805(value="10k")
v3p3_dig += r_fb_top[1]
r_fb_top[2] += u1[4]  # FB pin
u1[4] += r_fb_bot[1]
r_fb_bot[2] += gnd

# --- LDO Section (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig    # INPUT
u2[1] += gnd         # ADJ/GND
u2[2, 4] += v3p3_ana # OUTPUT_1, OUTPUT_2

# LDO Decoupling/Stability
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += v3p3_dig
c_ldo_in[2] += gnd

c_ldo_dec = C_0805(value="100nF")
c_ldo_dec[1] += v3p3_dig
c_ldo_dec[2] += gnd

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += v3p3_ana
c_ldo_out[2] += gnd

ERC()
