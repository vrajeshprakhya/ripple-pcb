from skidl import *

# Define Nets
# Power
v33 = Net("3V3")
v12 = Net("12V")
gnd = Net("GND")

# Control/Clock
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")

# PCIe TX/RX Pairs
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ESD Protection for TX and RX pairs
# Pins: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0
esd1[2] += petn0
esd1[3] += gnd
esd1[4] += perp0
esd1[5] += pern0
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# ESD Protection for Reference Clock
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += refclk_p
esd2[2] += refclk_n
esd2[3] += gnd
esd2[8] += gnd
esd2[4] += NC
esd2[5] += NC
esd2[6] += NC
esd2[7] += NC
esd2[9] += NC
esd2[10] += NC

# Decoupling Capacitors
# 100nF for the ESD protection ICs (connected to the primary power rail 3V3)
c_dec1 = C_0805(value="100nF")
c_dec1[1] += v33
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += v33
c_dec2[2] += gnd

# Bulk decoupling for power rails
c_v33_bulk = C_0805(value="10uF")
c_v33_bulk[1] += v33
c_v33_bulk[2] += gnd

c_v12_bulk = C_0805(value="10uF")
c_v12_bulk[1] += v12
c_v12_bulk[2] += gnd

ERC()
