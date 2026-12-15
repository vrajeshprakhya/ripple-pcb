from skidl import *

# Define Nets
# Power
v33 = Net("3V3")
v12 = Net("12V")
gnd = Net("GND")

# Control/Clock
perst = Net("PERST")
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")

# PCIe Differential Pairs (Output to the endpoint/internal logic)
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Filtering
c_dec = C_0805(value="100nF")
c_dec[1] += v33
c_dec[2] += gnd

# Reset Pull-up
r_perst = R_0805(value="10k")
r_perst[1] += perst
r_perst[2] += v33

# ESD Protection for high speed pairs
# TPD4E05U06: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 8:GND
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# RX Pair Protection (PERp0, PERn0)
esd1[1] += perp0
esd1[2] += pern0

# TX Pair Protection (PETp0, PETn0)
# PCIe TX lines require AC coupling capacitors
c_txp = C_0805(value="100nF")
c_txn = C_0805(value="100nF")

petp0 += c_txp[1]
c_txp[2] += esd1[4]

petn0 += c_txn[1]
c_txn[2] += esd1[5]

# Reference Clock (Direct routing to endpoint)
# No specific protection requested for clock, but typically follows similar paths
# refclk_p and refclk_n are defined as input nets.

ERC()
