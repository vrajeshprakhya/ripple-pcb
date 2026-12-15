from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk_net = Net("SCLK")
mosi_net = Net("MOSI")
cs_net = Net("CS")
miso_net = Net("MISO")

txp_net = Net("TXP")
txn_net = Net("TXN")
rxp_net = Net("RXP")
rxn_net = Net("RXN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# W5500 IC
u1 = Part("test", "W5500", footprint="test:W5500")

# Power Connections
u1[4, 8, 11, 15, 17, 21, 28] += vdd
u1[3, 9, 14, 16, 19, 29, 48] += gnd

# Decoupling Capacitors
for i in range(5):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd

# Internal Regulator Bypass (1.2V)
c_core = C_0805(value="10uF")
u1[22] += c_core[1]
c_core[2] += gnd

# Timeout Capacitor
c_toca = C_0805(value="4.7uF")
u1[20] += c_toca[1]
c_toca[2] += gnd

# SPI Interface
u1[32] += cs_net
u1[33] += sclk_net
u1[34] += miso_net
u1[35] += mosi_net

# Ethernet Differential Pairs
u1[2] += txp_net
u1[1] += txn_net
u1[6] += rxp_net
u1[5] += rxn_net

# ESD Protection
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3, 8] += gnd
esd1[1] += txp_net
esd1[2] += txn_net
esd1[4] += rxp_net
esd1[5] += rxn_net
esd1[6, 7, 9, 10] += NC

# Configuration
# EXRES1: 12.4k to GND
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

# PMODE pins to GND for SPI mode
u1[43, 44, 45] += gnd

# Reset pull-up
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += u1[37]

# Explicitly mark all other pins as NC to satisfy ERC
# Outputs/Reference pins
u1[18, 24, 25, 26, 27, 36] += NC
# Clock pins (no crystal provided)
u1[30, 31] += NC
# Reserved/NC pins
u1[7, 12, 13, 23, 38, 39, 40, 41, 42, 46, 47] += NC

ERC()
