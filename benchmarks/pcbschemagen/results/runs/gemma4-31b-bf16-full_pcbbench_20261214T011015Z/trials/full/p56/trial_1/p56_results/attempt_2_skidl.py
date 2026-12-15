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
clk_25mhz = Net("CLK_25MHZ")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "W5500", footprint="test:W5500")
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# W5500 Power Connections
u1[4, 8, 11, 15, 17, 21] += vdd
u1[28] += vdd
u1[3, 9, 14, 16, 19, 29, 48] += gnd

# W5500 Decoupling
for i in range(6):
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd

# Internal Regulator and Timeout Caps
c_reg = C_0805(value="10uF")
c_reg[1] += u1[22]
c_reg[2] += gnd

c_tcap = C_0805(value="4.7uF")
c_tcap[1] += u1[20]
c_tcap[2] += gnd

# SPI Interface
u1[32] += cs_net
u1[33] += sclk_net
u1[34] += miso_net
u1[35] += mosi_net

# Ethernet PHY Interface
u1[2] += txp_net
u1[1] += txn_net
u1[6] += rxp_net
u1[5] += rxn_net

# ESD Protection for Ethernet Lines
esd1[1] += txp_net
esd1[2] += txn_net
esd1[4] += rxp_net
esd1[5] += rxn_net
esd1[3, 8] += gnd
esd1[6, 7, 9, 10] += NC

# Configuration
r_exres = R_0805(value="12.4k")
r_exres[1] += u1[10]
r_exres[2] += gnd

u1[43, 44, 45] += gnd # PMODE 000
u1[37] += vdd         # RSTn High
u1[30] += clk_25mhz   # Clock Input

# Explicitly mark all unused/output pins as NC to satisfy ERC
u1[31] += NC          # XO (Crystal Output - not used with external clock)
u1[36] += NC          # INTn (Interrupt output)
u1[7, 12, 13, 23, 38, 39, 40, 41, 42, 46, 47] += NC
u1[24, 25, 26, 27] += NC # LEDs
u1[18] += NC          # VBG

ERC()
