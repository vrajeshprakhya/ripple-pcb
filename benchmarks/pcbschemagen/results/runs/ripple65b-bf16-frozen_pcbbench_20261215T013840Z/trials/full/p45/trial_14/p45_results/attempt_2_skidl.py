from skidl import *

# ============================================================
# Nets
# ============================================================
vin12     = Net("VIN12")
gnd       = Net("GND")
v3p3_dig  = Net("V3P3_DIG")
v3p3_ana  = Net("V3P3_ANA")
sw        = Net("SW")
fb        = Net("FB")
boot      = Net("BOOT")

# ============================================================
# Passive templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# 12V input bulk + decoupling
# ============================================================
c_in_bulk = C_0805(value="10uF")
c_in_bulk[1] += vin12
c_in_bulk[2] += gnd

c_in_dec = C_0805(value="100nF")
c_in_dec[1] += vin12
c_in_dec[2] += gnd

# ============================================================
# Buck regulator: TPS54302  (12V -> 3.3V digital rail)
# ============================================================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += gnd        # GND
u1[2] += sw         # SW
u1[3] += vin12      # VIN
u1[4] += fb         # FB
u1[5] += NC         # EN (floating = enabled)
u1[6] += boot       # BOOT

# Buck inductor VIN12 -> SW
l1 = L_0805(value="10uH")
l1[1] += vin12
l1[2] += sw

# Input decoupling for the buck IC
c_buck_vin = C_0805(value="100nF")
c_buck_vin[1] += vin12
c_buck_vin[2] += gnd

# Bootstrap capacitor BOOT -> SW
c_buck_boot = C_0805(value="100nF")
c_buck_boot[1] += boot
c_buck_boot[2] += sw

# Output filtering: V3P3_DIG
c_buck_out1 = C_0805(value="100uF")
c_buck_out1[1] += v3p3_dig
c_buck_out1[2] += gnd

c_buck_out2 = C_0805(value="100nF")
c_buck_out2[1] += v3p3_dig
c_buck_out2[2] += gnd

# Feedback divider:  VOUT = 0.8V * (1 + R1/R2) = 0.8 * (1 + 6.8k/2.2k) ~ 3.27V
r_fb1 = R_0805(value="6.8k")
r_fb1[1] += v3p3_dig
r_fb1[2] += fb

r_fb2 = R_0805(value="2.2k")
r_fb2[1] += fb
r_fb2[2] += gnd

# ============================================================
# Low-noise LDO: TLV1117-33 (12V -> 3.3V analog rail)
# ============================================================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += gnd        # ADJ/GND
u2[2] += v3p3_ana   # OUTPUT_1
u2[3] += vin12      # INPUT
u2[4] += v3p3_ana   # OUTPUT_2

# Input decoupling for the LDO
c_ldo_in1 = C_0805(value="10uF")
c_ldo_in1[1] += vin12
c_ldo_in1[2] += gnd

c_ldo_in2 = C_0805(value="100nF")
c_ldo_in2[1] += vin12
c_ldo_in2[2] += gnd

# Output filtering for the analog rail
c_ldo_out1 = C_0805(value="10uF")
c_ldo_out1[1] += v3p3_ana
c_ldo_out1[2] += gnd

c_ldo_out2 = C_0805(value="100nF")
c_ldo_out2[1] += v3p3_ana
c_ldo_out2[2] += gnd

ERC()
