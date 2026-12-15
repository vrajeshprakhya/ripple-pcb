from skidl import *

# Define Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")
v3v3     = Net("3V3")
v12      = Net("12V")
gnd      = Net("GND")

petp0    = Net("PETp0")
petn0    = Net("PETn0")
perp0    = Net("PERp0")
pern0    = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Create a Connector part to represent the PCIe interface and resolve ERC "no driver" errors
# We define a custom part for the connector to map the nets to physical pins
PCIe_Conn = Part("test", "PCIe_Conn", footprint="test:PCIe_Conn")
# Assigning pins to the connector to ensure all nets are attached
PCIe_Conn[1] += v12
PCIe_Conn[2] += v3v3
PCIe_Conn[3] += gnd
PCIe_Conn[4] += perst
PCIe_Conn[5] += refclk_p
PCIe_Conn[6] += refclk_n
PCIe_Conn[7] += petp0
PCIe_Conn[8] += petn0
PCIe_Conn[9] += perp0
PCIe_Conn[10] += pern0

# Power Decoupling for the 3.3V rail
c_dec = C_0805(value="100nF")
c_dec[1] += v3v3
c_dec[2] += gnd

# ESD Protection for High Speed Pairs
# TPD4E05U06: 4-channel ESD protection
# Pins: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# TX Pair Protection (Channel 1)
petp0 += esd1[1]
petn0 += esd1[2]

# RX Pair Protection (Channel 2)
perp0 += esd1[4]
pern0 += esd1[5]

# Grounding ESD chip
esd1[3] += gnd
esd1[8] += gnd

# Mark unused pins NC
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

ERC()
