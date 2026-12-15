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

# ---------------- ICs ----------------
u1 = Part("test", "TPS54302",    footprint="test:TPS54302")
u2 = Part("test", "TLV1117-33",  footprint="test:TLV1117-33")

# ---------------- TPS54302 pin connections ----------------
u1[1] += gnd       # GND
u1[2] += sw        # SW  -> inductor
u1[3] += vin12     # VIN
u1[4] += fb        # FB  -> feedback divider
u1[5] += en        # EN  -> enable divider
u1[6] += boot      # BOOT -> bootstrap cap

# ---------------- Inductor: SW -> V3P3_DIG ----------------
l1 = L_0805(value="22uH")
l1[1] += sw
l1[2] += v3p3_dig

# ---------------- Feedback divider (Vout = 0.8*(1+R1/R2) = 3.3V) ----------------
r1 = R_0805(value="100k")   # V3P3_DIG -> FB
r2 = R_0805(value="32k")    # FB -> GND
v3p3_dig += r1[1]
r1[2] += fb
fb += r2[1]
r2[2] += gnd

# ---------------- EN divider (EN = 12*47/147 = 3.84V > 1.30V) ----------------
r3 = R_0805(value="100k")   # VIN12 -> EN
r4 = R_0805(value="47k")    # EN -> GND
vin12 += r3[1]
r3[2] += en
en += r4[1]
r4[2] += gnd

# ---------------- Bootstrap capacitor (BOOT <-> SW) ----------------
c_boot = C_0805(value="100nF")
c_boot[1] += boot
c_boot[2] += sw

# ---------------- Input capacitors (VIN12 <-> GND) ----------------
c_vin1 = C_0805(value="10uF")
c_vin1[1] += vin12
c_vin1[2] += gnd
c_vin2 = C_0805(value="100nF")
c_vin2[1] += vin12
c_vin2[2] += gnd

# ---------------- Output capacitors (V3P3_DIG <-> GND) ----------------
c_vout1 = C_0805(value="10uF")
c_vout1[1] += v3p3_dig
c_vout1[2] += gnd
c_vout2 = C_0805(value="100nF")
c_vout2[1] += v3p3_dig
c_vout2[2] += gnd

# ---------------- TPS54302 decoupling (100nF) ----------------
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vin12
c_dec1[2] += gnd

# ---------------- TLV1117-33 pin connections ----------------
u2[1] += gnd          # ADJ/GND
u2[2] += v3p3_ana     # OUTPUT_1
u2[3] += v3p3_dig     # INPUT
u2[4] += v3p3_ana     # OUTPUT_2 (tab)

# ---------------- LDO input decoupling (100nF) ----------------
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += v3p3_dig
c_ldo_in[2] += gnd

# ---------------- LDO output capacitors (V3P3_ANA <-> GND) ----------------
c_ldo_out1 = C_0805(value="10uF")
c_ldo_out1[1] += v3p3_ana
c_ldo_out1[2] += gnd
c_ldo_out2 = C_0805(value="100nF")
c_ldo_out2[1] += v3p3_ana
c_ldo_out2[2] += gnd

ERC()
