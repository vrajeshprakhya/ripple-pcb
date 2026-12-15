from skidl import *

# Define Nets
# Power
v3v3 = Net("3V3")
v12  = Net("12V")
gnd  = Net("GND")

# Input Signals
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
perst    = Net("PERST")

# Output Signals
pet_p0 = Net("PETp0")
pet_n0 = Net("PETn0")
per_p0 = Net("PERp0")
per_n0 = Net("PERn0")

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Power Decoupling for the interface rail
c_dec = C_0805(value="100nF")
c_dec[1] += v3v3
c_dec[2] += gnd

# ESD Protection for High Speed Pairs
# TPD4E05U06 Pins: 1:D1+, 2:D1-, 3:GND, 4:D2+, 5:D2-, 6:NC, 7:NC, 8:GND, 9:NC, 10:NC
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += pet_p0  # D1+ protects PETp0
esd1[2] += pet_n0  # D1- protects PETn0
esd1[3] += gnd
esd1[4] += per_p0  # D2+ protects PERp0
esd1[5] += per_n0  # D2- protects PERn0
esd1[6] += NC
esd1[7] += NC
esd1[8] += gnd
esd1[9] += NC
esd1[10] += NC

# ESD Protection for Reference Clock
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[1] += refclk_p # D1+ protects REFCLK+
esd2[2] += refclk_n # D1- protects REFCLK-
esd2[3] += gnd
esd2[4] += NC       # D2+ unused
esd2[5] += NC       # D2- unused
esd2[6] += NC
esd2[7] += NC
esd2[8] += gnd
esd2[9] += NC
esd2[10] += NC

# PERST is routed directly as it is a low-speed control signal
# No specific ESD part assigned for single-ended PERST in the provided list, 
# but it is connected to the net.

ERC()
