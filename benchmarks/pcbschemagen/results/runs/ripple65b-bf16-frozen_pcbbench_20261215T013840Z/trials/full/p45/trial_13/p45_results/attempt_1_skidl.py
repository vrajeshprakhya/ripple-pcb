from skidl import *

# ---------- Nets ----------
VIN12     = Net("VIN12")
GND       = Net("GND")
V3P3_DIG  = Net("V3P3_DIG")
V3P3_ANA  = Net("V3P3_ANA")
SW        = Net("SW")
BOOT      = Net("BOOT")
FB        = Net("FB")

# ---------- Passive templates ----------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ============================================================
# Stage 1: TPS54302 buck  ->  V3P3_DIG (3.3 V digital)
# ============================================================
u1 = Part("test", "TPS54302", footprint="test:TPS54302")
u1[1] += GND            # GND
u1[2] += SW             # SW  (switch node)
u1[3] += VIN12          # VIN (12 V input)
u1[4] += FB             # FB  (feedback)
u1[5] += NC             # EN  (floating = enabled)
u1[6] += BOOT           # BOOT

# Buck inductor: SW -> L1 -> V3P3_DIG
l1 = L_0805(value="4.7uH")
SW      += l1[1]
l1[2]   += V3P3_DIG

# Feedback divider: V3P3_DIG - R1(47k) - FB - R2(15k) - GND
r1 = R_0805(value="47k")
r2 = R_0805(value="15k")
V3P3_DIG += r1[1]
r1[2]    += FB
FB       += r2[1]
r2[2]    += GND

# Bootstrap capacitor: BOOT -> C_BOOT -> SW
c_boot = C_0805(value="100nF")
BOOT       += c_boot[1]
c_boot[2]  += SW

# Input bulk + HF caps on VIN12
c_in_bulk = C_0805(value="10uF")
c_in_hf   = C_0805(value="100nF")
VIN12 += c_in_bulk[1]
c_in_bulk[2] += GND
VIN12 += c_in_hf[1]
c_in_hf[2]   += GND

# Output bulk + HF caps on V3P3_DIG (buck)
c_out_bulk = C_0805(value="10uF")
c_out_hf   = C_0805(value="100nF")
V3P3_DIG += c_out_bulk[1]
c_out_bulk[2] += GND
V3P3_DIG += c_out_hf[1]
c_out_hf[2]   += GND

# IC decoupling: 100nF between VIN (VDD) and GND for TPS54302
c_dec_buck = C_0805(value="100nF")
VIN12 += c_dec_buck[1]
c_dec_buck[2] += GND

# ============================================================
# Stage 2: TLV1117-33 LDO -> V3P3_ANA (3.3 V low-noise analog)
# ============================================================
u2 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u2[1] += GND            # ADJ/GND
u2[2] += V3P3_ANA       # OUTPUT_1
u2[3] += V3P3_DIG       # INPUT  (from buck 3.3 V rail)
u2[4] += V3P3_ANA       # OUTPUT_2 (paralleled with OUTPUT_1)

# LDO input cap (from V3P3_DIG)
c_ldi = C_0805(value="1uF")
V3P3_DIG += c_ldi[1]
c_ldi[2]  += GND

# LDO output bulk + HF caps on V3P3_ANA
c_ldo_bulk = C_0805(value="10uF")
c_ldo_hf   = C_0805(value="100nF")
V3P3_ANA += c_ldo_bulk[1]
c_ldo_bulk[2] += GND
V3P3_ANA += c_ldo_hf[1]
c_ldo_hf[2]   += GND

# IC decoupling: 100nF between INPUT (VDD) and GND for TLV1117-33
c_dec_ldo = C_0805(value="100nF")
V3P3_DIG += c_dec_ldo[1]
c_dec_ldo[2] += GND

ERC()
