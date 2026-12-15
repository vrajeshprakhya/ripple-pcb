from skidl import *

# Define Nets
gnd = Net("GND")
vdd33 = Net("3V3")
vdd12 = Net("12V")
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# PCIe Connector Simulation (to provide drivers/loads for ERC)
# We use a generic part to represent the physical interface
conn = Part("test", "PCIe_Conn", footprint="test:PCIe_Conn")
conn[1] += vdd12
conn[2] += vdd33
conn[3] += gnd
conn[4] += refclk_p
conn[5] += refclk_n
conn[6] += perst
conn[7] += petp0
conn[8] += petn0
conn[9] += perp0
conn[10] += pern0

# Power Decoupling for 3.3V rail
c_bulk = C_0805(value="10uF")
c_dec = C_0805(value="100nF")
c_bulk[1] += vdd33
c_bulk[2] += gnd
c_dec[1] += vdd33
c_dec[2] += gnd

# PERST# Pull-up resistor
r_perst = R_0805(value="10k")
r_perst[1] += perst
r_perst[2] += vdd33

# ESD Protection for High Speed Pairs
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd

# Channel 1: PET (Transmit) pair
esd1[1] += petp0
esd1[2] += petn0

# Channel 2: PER (Receive) pair
esd1[4] += perp0
esd1[5] += pern0

# Mark unused pins as NC
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# To ensure REFCLK and 12V are not "floating" (no load), 
# we simulate the connection to the endpoint logic/system
# by adding dummy resistors or simply relying on the connector pins.
# Since they are now connected to 'conn', they have pins attached.

ERC()
