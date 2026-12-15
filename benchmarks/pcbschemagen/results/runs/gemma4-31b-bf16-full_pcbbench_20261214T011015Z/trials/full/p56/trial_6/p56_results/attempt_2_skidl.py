from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs = Net("CS")
miso = Net("MISO")
txp = Net("TXP")
txn = Net("TXN")
rxp = Net("RXP")
rxn = Net("RXN")
clk_in = Net("CLK_IN") # External 25MHz clock source

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# W5500 Controller
u1 = Part("test", "W5500", footprint="test:W5500")

# Power Connections
u1[28] += vdd  # VDD
u1[4, 8, 11, 15, 17, 21] += vdd  # AVDD
u1[29] += gnd  # GND
u1[3, 9, 14, 16, 19, 48] += gnd  # AGND

# Decoupling Capacitors (100nF for each supply pin)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd

# Internal Regulator Bypass
c_reg = C_0805(value="10uF")
c_reg[1] += u1[22]
c_reg[2] += gnd

# SPI Interface
u1[32] += cs
u1[33] += sclk
u1[34] += miso
u1[35] += mosi

# Ethernet PHY Interface
u1[2] += txp
u1[1] += txn
u1[6] += rxp
u1[5] += rxn

# ESD Protection for Ethernet Lines
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += txp
esd1[2] += txn
esd1[4] += rxp
esd1[5] += rxn
esd1[3, 8] += gnd
esd1[6, 7, 9, 10] += NC

# Clocking
u1[30] += clk_in # Connect to external clock
u1[31] += NC     # XO not used with external clock input

# Configuration
# EXRES1: 12.4k to GND (Using 12k E24)
r_exres = R_0805(value="12k")
r_exres[1] += u1[10]
r_exres[2] += gnd

# TOCAP: 4.7uF to GND
c_tocap = C_0805(value="4.7uF")
c_tocap[1] += u1[20]
c_tocap[2] += gnd

# PMODE and Reset
u1[43, 44, 45] += gnd  # PMODE0, 1, 2 to GND for SPI mode
u1[37] += vdd          # RSTn high

# Unused Pins
u1[7] += NC    # DNC
u1[12, 13] += NC # NC
u1[18] += NC   # VBG
u1[23] += NC   # RSVD
u1[24, 25, 26, 27] += NC # LEDs
u1[36] += NC   # INTn
u1[38, 39, 40, 41, 42] += NC # RSVD
u1[46, 47] += NC # NC

ERC()
