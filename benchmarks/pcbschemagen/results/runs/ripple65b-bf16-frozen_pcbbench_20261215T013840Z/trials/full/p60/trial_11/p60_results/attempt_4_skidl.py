from skidl import *

# ============================================================
# Nets
# ============================================================
vin_12v  = Net("12V")        # 12V input from host slot
vin_3v3  = Net("3V3")        # 3.3V input from host slot (primary interface rail)
vdd_aux  = Net("VDD_AUX")    # 3.3V regulated from 12V via LDO
gnd      = Net("GND")        # Common ground

refclk_p = Net("REFCLK+")    # 100MHz differential reference clock (from host)
refclk_n = Net("REFCLK-")
perst    = Net("PERST")      # PERST# reset (active low, from host)

petp0    = Net("PETp0")      # PCIe TX pair to host (endpoint transmit)
petn0    = Net("PETn0")
perp0    = Net("PERp0")      # PCIe RX pair from host (endpoint receive)
pern0    = Net("PERn0")

# ============================================================
# Power: 12V -> 3.3V LDO (TLV1117-33)
# ============================================================
ldo = Part("test", "TLV1117-33", footprint="test:TLV1117-33")
ldo[3] += vin_12v    # INPUT
ldo[1] += gnd        # ADJ/GND (tied to GND for fixed 3.3V)
ldo[2] += vdd_aux    # OUTPUT_1
ldo[4] += NC         # OUTPUT_2 (unused)

# ============================================================
# 100nF decoupling capacitors
# ============================================================
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# LDO input decoupling (12V)
c_ldo_in = C_0805(value="100nF")
c_ldo_in[1] += vin_12v
c_ldo_in[2] += gnd

# LDO output decoupling (VDD_AUX)
c_ldo_out = C_0805(value="100nF")
c_ldo_out[1] += vdd_aux
c_ldo_out[2] += gnd

# Main 3V3 rail decoupling
c_main = C_0805(value="100nF")
c_main[1] += vin_3v3
c_main[2] += gnd

# ============================================================
# ESD protection: PCIe TX pair + RX pair (ESD1)
# ============================================================
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0     # D1+ (TX+)
esd1[2] += petn0     # D1- (TX-)
esd1[3] += gnd       # GND
esd1[4] += perp0     # D2+ (RX+)
esd1[5] += pern0     # D2- (RX-)
esd1[6] += NC        # NC
esd1[7] += NC        # NC
esd1[8] += gnd       # GND
esd1[9] += NC        # NC
esd1[10] += NC       # NC

# ============================================================
# ESD protection: 100MHz REFCLK pair (ESD2)
# ============================================================
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += refclk_p  # D1+ (REFCLK+)
esd2[2] += refclk_n  # D1- (REFCLK-)
esd2[3] += gnd       # GND
esd2[4] += NC        # NC
esd2[5] += NC        # NC
esd2[6] += NC        # NC
esd2[7] += NC        # NC
esd2[8] += gnd       # GND
esd2[9] += NC        # NC
esd2[10] += NC       # NC

# ============================================================
# PERST# pull-up (10k to 3V3)
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
r_perst = R_0805(value="10k")
r_perst[1] += vin_3v3
r_perst[2] += perst

ERC()
