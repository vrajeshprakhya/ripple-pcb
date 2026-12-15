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
clk_25m = Net("CLK_25M")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# W5500 Ethernet Controller
u1 = Part("test", "W5500", footprint="test:W5500")

# Power Connections
u1[4, 8, 11, 15, 17, 21] += vdd  # AVDD
u1[28] += vdd                    # VDD
u1[3, 9, 14, 16, 19, 29, 48] += gnd # AGND and GND

# Decoupling Capacitors (100nF for each supply pin)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c_dec = C_0805(value="100nF")
    # We simulate the local decoupling by connecting to the rail
    c_dec[1] += vdd
    c_dec[2] += gnd

# Internal Regulator Bypass and Timeout Cap
c_1v2 = C_0805(value="10uF")
c_1v2[1] += u1[22]
c_1v2[2] += gnd

c_tcap = C_0805(value="4.7uF") # Using 4.7uF as per requirement
c_tcap[1] += u1[20]
c_tcap[2] += gnd

# SPI Interface
u1[32] += cs
u1[33] += sclk
u1[34] += miso
u1[35] += mosi

# Ethernet PHY Pins
u1[2] += txp
u1[1] += txn
u1[6] += rxp
u1[5] += rxn

# ESD Protection (TPD4E05U06)
# Channel 1: TX, Channel 2: RX
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[1] += txp
esd1[2] += txn
esd1[3] += gnd
esd1[4] += rxp
esd1[5] += rxn
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

# Configuration
r_exres = R_0805(value="12k")
r_exres[1] += u1[10]
r_exres[2] += gnd

u1[43] += gnd # PMODE2
u1[44] += gnd # PMODE1
u1[45] += gnd # PMODE0
u1[37] += vdd # RSTn (Pull up)
u1[30] += clk_25m # XI/CLKIN

# Unused Pins
u1[7] += NC
u1[12] += NC
u1[13] += NC
u1[18] += NC # VBG
u1[23] += NC # RSVD
u1[36] += NC # INTn
u1[38] += NC # RSVD
u1[39] += NC # RSVD
u1[40] += NC # RSVD
u1[41] += NC # RSVD
u1[42] += NC # RSVD
u1[46] += NC
u1[47] += NC

# LEDs (Not connected to external nets as per prompt, but marked NC or left open)
u1[24] += NC # SPDLED
u1[25] += NC # LINKLED
u1[26] += NC # DUPLED
u1[27] += NC # ACTLED
u1[31] += NC # XO

ERC()
