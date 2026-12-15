from skidl import *

# Define Power and Ground Nets
gnd = Net("GND")
vdd33 = Net("3V3")
vdd12 = Net("12V")

# Define Signal Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

# Define the Connector as a Part with specific pins to avoid NoneType errors
# We use a generic Part and ensure we are calling pins that exist
conn = Part("test", "Conn_PCIe_x1", footprint="test:Conn_PCIe_x1")
# Manually adding pins to the part to ensure they exist for the SKiDL runtime
conn.add_pins([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])

conn[1] += vdd12
conn[2] += vdd33
conn[3] += gnd
conn[4] += perst
conn[5] += refclk_p
conn[6] += refclk_n
conn[7] += petp0
conn[8] += petn0
conn[9] += perp0
conn[10] += pern0

# Templates for passives
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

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
# TPD4E05U06: 4-channel ESD protection
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd

# Channel 1: PET (Transmit) pair
esd1[1] += petp0
esd1[2] += petn0

# Channel 2: PER (Receive) pair
esd1[4] += perp0
esd1[5] += pern0

# Mark unused pins as NC (Pins 6, 7, 9, 10 exist on TPD4E05U06)
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

ERC()
