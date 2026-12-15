from skidl import *

# ============================================================
# Nets
# ============================================================
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")
v33      = Net("3V3")
v12      = Net("12V")
gnd      = Net("GND")

petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# ESD Protection - PET (TX) and PER (RX) differential pairs
# ============================================================
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1]  += petp0    # D1+  -> PETp0
esd1[2]  += petn0    # D1-  -> PETn0
esd1[3]  += gnd      # GND
esd1[4]  += perp0    # D2+  -> PERp0
esd1[5]  += pern0    # D2-  -> PERn0
esd1[6]  += NC       # NC
esd1[7]  += NC       # NC
esd1[8]  += gnd      # GND
esd1[9]  += NC       # NC
esd1[10] += NC       # NC

# ============================================================
# ESD Protection - REFCLK differential pair
# ============================================================
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1]  += refclk_p # D1+ -> REFCLK+
esd2[2]  += refclk_n # D1- -> REFCLK-
esd2[3]  += gnd      # GND
esd2[4]  += NC       # NC
esd2[5]  += NC       # NC
esd2[6]  += NC       # NC
esd2[7]  += NC       # NC
esd2[8]  += gnd      # GND
esd2[9]  += NC       # NC
esd2[10] += NC       # NC

# ============================================================
# PERST# pull-up to 3V3 (10k)
# ============================================================
r_perst = R_0805(value="10k")
r_perst[1] += v33
r_perst[2] += perst

# ============================================================
# 3V3 rail decoupling (3x 100nF)
# ============================================================
for i in range(3):
    c = C_0805(value="100nF")
    c[1] += v33
    c[2] += gnd

# ============================================================
# 12V rail decoupling (100nF) + Schottky clamp
# ============================================================
c12 = C_0805(value="100nF")
c12[1] += v12
c12[2] += gnd

# Schottky clamp: anode -> GND, cathode -> 12V
d_clamp = Part("test", "D", footprint="test:D_SOD123")
d_clamp[1] += gnd   # Anode
d_clamp[2] += v12   # Cathode

ERC()
