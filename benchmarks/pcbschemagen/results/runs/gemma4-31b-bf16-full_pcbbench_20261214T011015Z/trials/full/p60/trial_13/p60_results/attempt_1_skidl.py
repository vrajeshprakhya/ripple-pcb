from skidl import *

# Define Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")
vdd_3v3 = Net("3V3")
vdd_12v = Net("12V")
gnd = Net("GND")

petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling for the interface section
c_dec = C_0805(value="100nF")
c_dec[1] += vdd_3v3
c_dec[2] += gnd

# ESD Protection for High Speed Pairs
# TPD4E05U06: [1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC]
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += petp0    # TX+
esd1[2] += petn0    # TX-
esd1[3] += gnd
esd1[4] += perp0    # RX+
esd1[5] += pern0    # RX-
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# The signals REFCLK+, REFCLK-, and PERST are routed as-is to the endpoint
# as they are input nodes for this interface design.

ERC()
