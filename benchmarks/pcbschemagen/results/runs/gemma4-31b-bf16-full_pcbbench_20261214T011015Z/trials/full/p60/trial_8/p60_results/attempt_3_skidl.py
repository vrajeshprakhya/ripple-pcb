from skidl import *

# Define Nets
v3v3 = Net("3V3")
v12  = Net("12V")
gnd  = Net("GND")
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")
pet_p0 = Net("PETp0")
pet_n0 = Net("PETn0")
per_p0 = Net("PERp0")
per_n0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling and Filtering
# 3.3V Decoupling
c_dec3v3 = C_0805(value="100nF")
c_dec3v3[1] += v3v3
c_dec3v3[2] += gnd

# 12V Bulk Filter (Ensures 12V net has a pin attachment for ERC)
c_bulk12v = C_0805(value="10uF")
c_bulk12v[1] += v12
c_bulk12v[2] += gnd

# PERST Pull-up (Ensures PERST net has a pin attachment and defined state)
r_perst_pu = R_0805(value="10k")
r_perst_pu[1] += v3v3
r_perst_pu[2] += perst

# ESD Protection for High Speed Pairs (TX and RX)
# Pins: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += pet_p0
esd1[2] += pet_n0
esd1[3] += gnd
esd1[4] += per_p0
esd1[5] += per_n0
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# ESD Protection for Reference Clock
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += refclk_p
esd2[2] += refclk_n
esd2[3] += gnd
esd2[4] += NC
esd2[5] += NC
esd2[6] += NC
esd2[7] += NC
esd2[8] += gnd
esd2[9] += NC
esd2[10] += NC

ERC()
