from skidl import *

# Define Nets
v33 = Net("3V3")
v12 = Net("12V")
gnd = Net("GND")
perst = Net("PERST")
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Define a Connector part to provide pins for the input nets
# This prevents "No pins attached" ERC errors.
# Pins: 1:12V, 2:3V3, 3:GND, 4:PERST, 5:REFCLK+, 6:REFCLK-, 7:PETp0, 8:PETn0, 9:PERp0, 10:PERn0
pcie_conn = Part("test", "PCIe_x1_Slot", footprint="test:PCIe_x1_Slot")
pcie_conn[1] += v12
pcie_conn[2] += v33
pcie_conn[3] += gnd
pcie_conn[4] += perst
pcie_conn[5] += refclk_p
pcie_conn[6] += refclk_n
# TX/RX pins will be connected via components below

# Power Filtering
c_dec = C_0805(value="100nF")
c_dec[1] += v33
c_dec[2] += gnd

# Reset Pull-up
r_perst = R_0805(value="10k")
r_perst[1] += perst
r_perst[2] += v33

# ESD Protection
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# RX Pair: Connector -> ESD -> Internal Net
pcie_conn[9] += esd1[1]
esd1[1] += perp0

pcie_conn[10] += esd1[2]
esd1[2] += pern0

# TX Pair: Connector -> AC Cap -> ESD -> Internal Net
c_txp = C_0805(value="100nF")
pcie_conn[7] += c_txp[1]
c_txp[2] += esd1[4]
esd1[4] += petp0

c_txn = C_0805(value="100nF")
pcie_conn[8] += c_txn[1]
c_txn[2] += esd1[5]
esd1[5] += petn0

ERC()
