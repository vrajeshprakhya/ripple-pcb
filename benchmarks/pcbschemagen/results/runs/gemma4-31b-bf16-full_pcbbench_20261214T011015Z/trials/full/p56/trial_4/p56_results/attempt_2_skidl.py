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
clk_in = Net("CLK_IN")
clk_out = Net("CLK_OUT")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ICs
u1 = Part("test", "W5500", footprint="test:W5500")
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

# W5500 Power and Ground
# Analog Supply (AVDD)
u1[4, 8, 11, 15, 17, 21] += vdd
# Digital Supply (VDD)
u1[28] += vdd
# Ground (AGND and GND)
u1[3, 9, 14, 16, 19, 29, 48] += gnd

# Decoupling Capacitors (100nF for each supply pin)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c = C_0805(value="100nF")
    c[1] += u1[pin]
    c[2] += gnd

# Internal Regulator Bypass (1.2V)
c_reg = C_0805(value="10uF")
c_reg[1] += u1[22]
c_reg[2] += gnd

# Timeout Capacitor
c_tcap = C_0805(value="4.7uF")
c_tcap[1] += u1[20]
c_tcap[2] += gnd

# SPI Interface
u1[32] += cs_net
u1[33] += sclk_net
u1[34] += miso_net
u1[35] += mosi_net

# Ethernet PHY Interface
u1[1] += txn_net
u1[2] += txp_net
u1[5] += rxn_net
u1[6] += rxp_net

# ESD Protection for Ethernet Lines
esd1[3, 8] += gnd
esd1[1] += txp_net
esd1[2] += txn_net
esd1[4] += rxp_net
esd1[5] += rxn_net
esd1[6, 7, 9, 10] += NC

# Clock Interface (Fixes ERC Unconnected Pin errors)
u1[30] += clk_in
u1[31] += clk_out

# Configuration
# EXRES1: 12.4k to GND
r_exres = R_0805(value="12.4k")
r_exres[1] += u1[10]
r_exres[2] += gnd

# PMODE pins to GND for SPI mode
u1[43, 44, 45] += gnd

# Reset pull-up
r_rst = R_0805(value="10k")
r_rst[1] += vdd
r_rst[2] += u1[37]

# Unused pins
u1[7] += NC
u1[12, 13] += NC
u1[18] += NC # VBG
u1[23] += NC # RSVD
u1[24, 25, 26, 27] += NC # LEDs
u1[36] += NC # INTn
u1[38, 39, 40, 41, 42] += NC # RSVD
u1[46, 47] += NC

ERC()
