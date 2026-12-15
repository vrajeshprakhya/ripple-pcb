from skidl import *

# Define Nets
# High Speed Differential Pairs
refclk_p = Net("REFCLK+")
refclk_n = Net("REFCLK-")
pet_p = Net("PETp0")
pet_n = Net("PETn0")
per_p = Net("PERp0")
per_n = Net("PERn0")

# Control and Power
perst = Net("PERST")
v3v = Net("3V3")
v12 = Net("12V")
gnd = Net("GND")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ESD Protection for TX Pair (PETp0/PETn0)
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += pet_p
esd1[2] += pet_n
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# ESD Protection for RX Pair (PERp0/PERn0)
esd2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd2[4] += per_p
esd2[5] += per_n
esd2[3] += gnd
esd2[8] += gnd
esd2[1] += NC
esd2[2] += NC
esd2[6] += NC
esd2[7] += NC
esd2[9] += NC
esd2[10] += NC

# PERST Reset Pull-up
r_perst = R_0805(value="10k")
r_perst[1] += v3v
r_perst[2] += perst

# Power Decoupling for 3.3V Rail
c_dec1 = C_0805(value="100nF")
c_dec1[1] += v3v
c_dec1[2] += gnd

c_dec2 = C_0805(value="1uF")
c_dec2[1] += v3v
c_dec2[2] += gnd

# Reference Clock connections (Direct pass-through to system)
# No specific components requested for clock conditioning, 
# but nets are defined for the interface.

ERC()
