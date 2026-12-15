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

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "W5500", footprint="test:W5500")
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# W5500 Power Connections
# AVDD pins: 4, 8, 11, 15, 17, 21
u1[4, 8, 11, 15, 17, 21] += vdd
# AGND pins: 3, 9, 14, 16, 19, 48
u1[3, 9, 14, 16, 19, 48] += gnd
# VDD pin: 28
u1[28] += vdd
# GND pin: 29
u1[29] += gnd

# Decoupling for every VDD/AVDD pin (100nF)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += u1[pin]
    c_dec[2] += gnd

# Internal Regulator Bypass (1.2V)
c_reg = C_0805(value="10uF")
c_reg[1] += u1[22]
c_reg[2] += gnd

# Timeout Capacitor
c_tcap = C_0805(value="4.7uF")
c_tcap[1] += u1[20]
c_tcap[2] += gnd

# SPI Interface
u1[32] += cs
u1[33] += sclk
u1[34] += miso
u1[35] += mosi

# Configuration
# EXRES1: 12.4k to GND
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

# PMODE pins to GND
u1[43, 44, 45] += gnd

# Reset pull-up
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += u1[37]

# Ethernet Physical Interface and ESD Protection
# TX Pair
u1[2] += esd[1] # TXP -> D1+
esd[1] += txp
u1[1] += esd[2] # TXN -> D1-
esd[2] += txn

# RX Pair
u1[6] += esd[4] # RXP -> D2+
esd[4] += rxp
u1[5] += esd[5] # RXN -> D2-
esd[5] += rxn

# ESD Ground
esd[3, 8] += gnd

# Mark all unused pins as NC to satisfy ERC
u1[7] += NC
u1[12] += NC
u1[13] += NC
u1[18] += NC # VBG
u1[23] += NC
u1[24] += NC # SPDLED
u1[25] += NC # LINKLED
u1[26] += NC # DUPLED
u1[27] += NC # ACTLED
u1[30] += NC # XI/CLKIN
u1[31] += NC # XO
u1[36] += NC # INTn
u1[38] += NC
u1[39] += NC
u1[40] += NC
u1[41] += NC
u1[42] += NC
u1[46] += NC
u1[47] += NC

# ESD NC pins
esd[6, 7, 9, 10] += NC

ERC()
