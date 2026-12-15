from skidl import *

# ============================================================
# Nets
# ============================================================
vin_12v = Net("12V")
vdd_3v3 = Net("3V3")
gnd     = Net("GND")

refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")

pet_p = Net("PETp0")
pet_n = Net("PETn0")
per_p = Net("PERp0")
per_n = Net("PERn0")

# ============================================================
# Power: 12V -> TLV1117-33 -> 3V3
# ============================================================
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd          # ADJ/GND
u1[2] += vdd_3v3      # OUTPUT_1
u1[3] += vin_12v      # INPUT
u1[4] += vdd_3v3      # OUTPUT_2

# ============================================================
# Decoupling capacitors
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO input decoupling
c1 = C_0805(value="100nF")
c1[1] += vin_12v
c1[2] += gnd

# LDO output decoupling (HF)
c2 = C_0805(value="100nF")
c2[1] += vdd_3v3
c2[2] += gnd

# Bulk decoupling on 3V3 rail
c3 = C_0805(value="10uF")
c3[1] += vdd_3v3
c3[2] += gnd

# ============================================================
# ESD protection - u2: REFCLK pair + PET pair
# ============================================================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += refclk_p     # D1+
u2[2] += refclk_n     # D1-
u2[3] += gnd          # GND
u2[4] += pet_p        # D2+
u2[5] += pet_n        # D2-
u2[6] += NC
u2[7] += NC
u2[8] += gnd          # GND
u2[9] += NC
u2[10] += NC

# ============================================================
# ESD protection - u3: PER pair + PERST#
# ============================================================
u3 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u3[1] += per_p        # D1+
u3[2] += per_n        # D1-
u3[3] += gnd          # GND
u3[4] += perst        # D2+ (single-ended use)
u3[5] += NC
u3[6] += NC
u3[7] += NC
u3[8] += gnd          # GND
u3[9] += NC
u3[10] += NC

# ============================================================
# PERST# pull-up to 3V3 (10k)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r1 = R_0805(value="10k")
r1[1] += vdd_3v3
r1[2] += perst

ERC()
