from skidl import *

# ---------------- Nets ----------------
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw        = Net("SW")
fb        = Net("FB")
en        = Net("EN")
boot      = Net("BOOT")

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------------- TPS54302 Buck (12V -> 3.3V) ----------------
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd          # GND
u1[2] += sw           # SW  -> switch node
u1[3] += vin12        # VIN = 12V input
u1[4] += fb           # FB  -> feedback divider
u1[5] += en           # EN  -> enable divider
u1[6] += boot         # BOOT-> bootstrap cap

# ---------------- TLV1117-33 LDO (3.3V low-noise analog) ----------------
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd                    # ADJ/GND
u2[2] += v3p3_ana               # OUTPUT_1 -> 3.3V analog
u2[3] += v3p3_dig               # INPUT  <- buck 3.3V rail
u2[4] += v3p3_ana               # OUTPUT_2 (tab) -> 3.3V analog

# ---------------- Buck feedback divider (Vout = 0.8*(1+R1/R2)) ----------------
# R1 = 47k top, R2 = 15k bottom -> Vout = 0.8*(1+47/15) = 3.31V
r_fb1 = R_0805(value="47k")
r_fb1[1] += v3p3_dig
r_fb1[2] += fb

r_fb2 = R_0805(value="15k")
r_fb2[1] += fb
r_fb2[2] += gnd

# ---------------- Buck enable divider (VIN12 -> EN -> GND) ----------------
# 100k / 47k -> VEN = 12*47/147 = 3.84V (> 1.30V required)
r_en1 = R_0805(value="100k")
r_en1[1] += vin12
r_en1[2] += en

r_en2 = R_0805(value="47k")
r_en2[1] += en
r_en2[2] += gnd

# ---------------- Buck switch-node inductor ----------------
l1 = L_0805(value="10uH")
l1[1] += sw
l1[2] += v3p3_dig

# ---------------- Bootstrap capacitor (SW -> BOOT) ----------------
c_boot = C_0805(value="100nF")
c_boot[1] += sw
c_boot[2] += boot

# ---------------- Input bulk capacitor ----------------
c_in = C_0805(value="10uF")
c_in[1] += vin12
c_in[2] += gnd

# ---------------- TPS54302 decoupling (VIN pin3 -> GND pin1) ----------------
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vin12
c_dec1[2] += gnd

# ---------------- Buck output capacitor ----------------
c_out = C_0805(value="10uF")
c_out[1] += v3p3_dig
c_out[2] += gnd

# ---------------- TLV1117-33 decoupling (INPUT pin3 -> GND pin1) ----------------
c_dec2 = C_0805(value="100nF")
c_dec2[1] += v3p3_dig
c_dec2[2] += gnd

# ---------------- LDO output capacitor ----------------
c_ldo_out = C_0805(value="10uF")
c_ldo_out[1] += v3p3_ana
c_ldo_out[2] += gnd

ERC()
