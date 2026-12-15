from skidl import *

# Define nets
vin12 = Net("VIN12")
v3p3_dig = Net("V3P3_DIG")
v3p3_ana = Net("V3P3_ANA")
gnd = Net("GND")

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")
D_BAT165 = Part("test", "D", TEMPLATE, footprint="test:BAT165")

# --- Stage 1: Buck Regulator (TPS54302) ---
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd            # GND
u1[2] += Net("SW")       # SW
u1[3] += vin12           # VIN
u1[4] += Net("FB")       # FB
u1[5] += NC              # EN (Floating = Enabled)
u1[6] += Net("BOOT")     # BOOT

# Buck Input Cap and Decoupling
cin_buck = C_0805(value="10uF")
cin_buck[1] += vin12
cin_buck[2] += gnd

cdec_u1 = C_0805(value="100nF")
cdec_u1[1] += vin12
cdec_u1[2] += gnd

# Bootstrap Capacitor
cboot = C_0805(value="100nF")
cboot[1] += Net("BOOT")
cboot[2] += Net("SW")

# Power Stage: Inductor and Diode
l1 = L_0805(value="4.7uH")
l1[1] += Net("SW")
l1[2] += v3p3_dig

d1 = D_BAT165()
d1[1] += gnd             # Anode
d1[2] += Net("SW")       # Cathode

# Output Cap
cout_buck = C_0805(value="10uF")
cout_buck[1] += v3p3_dig
cout_buck[2] += gnd

# Feedback Divider (Vout = 3.3V)
rfb_top = R_0805(value="47k")
rfb_bot = R_0805(value="10k")
v3p3_dig += rfb_top[1]
rfb_top[2] += Net("FB")
Net("FB") += rfb_bot[1]
rfb_bot[2] += gnd

# --- Stage 2: LDO Regulator (TLV1117-33) ---
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd             # ADJ/GND
u2[3] += v3p3_dig        # INPUT
u2[2] += v3p3_ana        # OUTPUT_1
u2[4] += v3p3_ana        # OUTPUT_2

# LDO Input and Output Caps
cin_ldo = C_0805(value="10uF")
cin_ldo[1] += v3p3_dig
cin_ldo[2] += gnd

cout_ldo = C_0805(value="10uF")
cout_ldo[1] += v3p3_ana
cout_ldo[2] += gnd

# LDO Decoupling
cdec_u2 = C_0805(value="100nF")
cdec_u2[1] += v3p3_dig
cdec_u2[2] += gnd

ERC()
