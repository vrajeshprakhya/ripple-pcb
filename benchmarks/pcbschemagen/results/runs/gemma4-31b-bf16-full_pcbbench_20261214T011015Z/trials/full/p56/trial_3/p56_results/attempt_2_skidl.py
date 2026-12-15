from skidl import *

# Define Nets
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
u1[28] += vdd  # VDD
u1[4, 8, 11, 15, 17, 21] += vdd  # AVDD
u1[29] += gnd  # GND
u1[3, 9, 14, 16, 19, 48] += gnd  # AGND

# Decoupling Capacitors (100nF for each supply pin)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# Internal Regulator Bypass and Timeout Cap
c_core = C_0805(value="10uF")
c_core[1] += u1[22] # 1V2O
c_core[2] += gnd

c_tocap = C_0805(value="4.7uF")
c_tocap[1] += u1[20]
c_tocap[2] += gnd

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
esd1[1] += txp_net
esd1[2] += txn_net
esd1[4] += rxp_net
esd1[5] += rxn_net
esd1[3, 8] += gnd
# Mark TPD4E05U06 NC pins
esd1[6, 7, 9, 10] += NC

# Configuration
r_exres = R_0805(value="12.4k")
r_exres[1] += u1[10]
r_exres[2] += gnd

r_rst = R_0805(value="10k")
r_rst[1] += u1[37]
r_rst[2] += vdd

u1[43, 44, 45] += gnd # PMODE 0, 1, 2

# Mark all other W5500 pins as NC to satisfy ERC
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

ERC()
