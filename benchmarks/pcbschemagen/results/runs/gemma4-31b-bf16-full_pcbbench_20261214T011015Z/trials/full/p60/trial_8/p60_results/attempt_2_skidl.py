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

# Instantiate a Connector to provide drivers for the input nets and avoid ERC errors
# This represents the physical PCIe x1 slot connector
pcie_conn = Part("test", "PCIe_x1_Conn", footprint="test:PCIe_x1_Conn")
pcie_conn[1] += v12
pcie_conn[2] += v3v3
pcie_conn[3] += gnd
pcie_conn[4] += perst
pcie_conn[5] += refclk_p
pcie_conn[6] += refclk_n
pcie_conn[7] += pet_p0
pcie_conn[8] += pet_n0
pcie_conn[9] += per_p0
pcie_conn[10] += per_n0

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling
c_dec = C_0805(value="100nF")
c_dec[1] += v3v3
c_dec[2] += gnd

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
