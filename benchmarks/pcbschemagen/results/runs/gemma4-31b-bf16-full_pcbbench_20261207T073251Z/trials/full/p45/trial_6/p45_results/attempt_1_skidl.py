from skidl import *

# Nets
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

# --- Buck Regulator: TPS54302 ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[3] += vin12      # VIN
u1[1] += gnd        # GND
u1[2] += sw_node    # SW
u1[4] += fb_node    # FB
u1[5] += NC         # EN (Floating = Enabled)
u1[6] += boot_node  # BOOT

# Buck Passives
l1 = L_0805(value="4.7uH")
l1[1] += sw_node
l1[2] += v3p3_dig

d1 = D_BAT165()
d1[2] += sw_node     # Cathode
d1[1] += gnd         # Anode

# Feedback Divider for 3.3V (Vref=0.75V)
r_fb1 = R_0805(value="100k")
r_fb2 = R_0805(value="22k")
v3p3_dig += r_fb1[1]
r_fb1[2] += fb_node
fb_node += r_fb2[1]
r_fb2[2] += gnd

# Buck Capacitors
c_in = C_0805(value="10uF")
c_in[1] += vin12
c_in[2] += gnd

c_out = C_0805(value="100uF")
c_out[1] += v3p3_dig
c_out[2] += gnd

c_boot = C_0805(value="100nF")
c_boot[1] += boot_node
c_boot[2] += sw_node

# Decoupling for u1 (VIN to GND)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vin12
c_dec1[2] += gnd

# --- LDO Regulator: TLV1117-33 ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[3] += v3p3_dig    # INPUT
u2[1] += gnd         # ADJ/GND
u2[2] += v3p3_ana    # OUTPUT_1
u2[4] += v3p3_ana    # OUTPUT_2

# LDO Capacitors
c_ldo_in = C_0805(value="10uF")
c_ldo_in[1] += v3p3_dig
c_ldo_in[2] += gnd

c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += v3p3_ana
c_ldo_out[2] += gnd

# Decoupling for u2 (INPUT to GND)
c_dec2 = C_0805(value="100nF")
c_dec2[1] += v3p3_dig
c_dec2[2] += gnd

ERC()
