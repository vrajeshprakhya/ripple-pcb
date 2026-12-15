from skidl import *

# ============================================================
# Nets
# ============================================================
vin_12v  = Net("12V")
vdd_3v3  = Net("3V3")
gnd      = Net("GND")
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")
petp0    = Net("PETp0")
petn0    = Net("PETn0")
perp0    = Net("PERp0")
pern0    = Net("PERn0")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# Power: 12V -> 3V3 LDO (TLV1117-33)
#   Pin 1: ADJ/GND   -> GND
#   Pin 2: OUTPUT_1  -> 3V3
#   Pin 3: INPUT     -> 12V
#   Pin 4: OUTPUT_2  -> 3V3 (tied to OUTPUT_1)
# ============================================================
u1 = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
u1[1] += gnd
u1[2] += vdd_3v3
u1[3] += vin_12v
u1[4] += vdd_3v3

# Decoupling on LDO input (12V to GND)
c1 = C_0805(value="100nF")
c1[1] += vin_12v
c1[2] += gnd

# Decoupling on 3V3 rail (per-IC 100nF rule)
c2 = C_0805(value="100nF")
c2[1] += vdd_3v3
c2[2] += gnd

# Bulk capacitance on 3V3 rail
c3 = C_0805(value="10uF")
c3[1] += vdd_3v3
c3[2] += gnd

# ============================================================
# ESD protection for PCIe differential TX/RX pairs
#   u2[1]=D1+  u2[2]=D1-  u2[3]=GND
#   u2[4]=D2+  u2[5]=D2-  u2[8]=GND
# ============================================================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += petp0      # D1+ -> PETp0 (TX+)
u2[2] += petn0      # D1- -> PETn0 (TX-)
u2[3] += gnd        # GND
u2[4] += perp0      # D2+ -> PERp0 (RX+)
u2[5] += pern0      # D2- -> PERn0 (RX-)
u2[6] += NC
u2[7] += NC
u2[8] += gnd        # GND
u2[9] += NC
u2[10] += NC

# ============================================================
# ESD protection for REFCLK pair and PERST#
#   u3[1]=D1+  u3[2]=D1-  u3[3]=GND
#   u3[4]=D2+  u3[8]=GND
# ============================================================
u3 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u3[1] += refclk_p   # D1+ -> REFCLK+
u3[2] += refclk_n   # D1- -> REFCLK-
u3[3] += gnd        # GND
u3[4] += perst      # D2+ -> PERST#
u3[5] += NC
u3[6] += NC
u3[7] += NC
u3[8] += gnd        # GND
u3[9] += NC
u3[10] += NC

# ============================================================
# PERST# pull-up to 3V3 (10k) - holds device out of reset
# ============================================================
r1 = R_0805(value="10k")
r1[1] += vdd_3v3
r1[2] += perst

ERC()
