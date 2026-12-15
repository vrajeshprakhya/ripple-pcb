from skidl import *

# Define Power and Ground Nets
gnd = Net("GND")
vdd33 = Net("3V3")
vdd12 = Net("12V")

# Define Input Nets
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst = Net("PERST")

# Define Output Nets (PCIe Endpoint side)
petp0 = Net("PETp0")
petn0 = Net("PETn0")
perp0 = Net("PERp0")
pern0 = Net("PERn0")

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

# Mark unused pins as NC
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# Reference Clock routing (Direct pass-through to endpoint logic)
# In a real system, these would go to the PCIe controller pins
# Here we treat them as the interface inputs.

ERC()
