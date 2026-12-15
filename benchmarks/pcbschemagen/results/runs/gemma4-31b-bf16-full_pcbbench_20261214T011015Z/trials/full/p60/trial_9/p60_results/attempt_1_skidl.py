from skidl import *

# Define Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")
vdd33    = Net("3V3")
vdd12    = Net("12V")
gnd      = Net("GND")

petp0    = Net("PETp0")
petn0    = Net("PETn0")
perp0    = Net("PERp0")
pern0    = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ESD Protection for High Speed Pairs
# TPD4E05U06: [1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC]
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0
esd1[2] += petn0
esd1[3] += gnd
esd1[4] += perp0
esd1[5] += pern0
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# PERST# Pull-up
r_perst = R_0805(value="10k")
r_perst[1] += vdd33
r_perst[2] += perst

# Power Decoupling
# 3.3V Decoupling
c_3v3_dec = C_0805(value="100nF")
c_3v3_dec[1] += vdd33
c_3v3_dec[2] += gnd

c_3v3_bulk = C_0805(value="10uF")
c_3v3_bulk[1] += vdd33
c_3v3_bulk[2] += gnd

# 12V Decoupling
c_12v_dec = C_0805(value="100nF")
c_12v_dec[1] += vdd12
c_12v_dec[2] += gnd

c_12v_bulk = C_0805(value="10uF")
c_12v_bulk[1] += vdd12
c_12v_bulk[2] += gnd

# Reference Clock connections (Direct pass-through to endpoint)
# These are treated as input nodes to the system
# In a real PCB, these would connect to the connector pins

ERC()
