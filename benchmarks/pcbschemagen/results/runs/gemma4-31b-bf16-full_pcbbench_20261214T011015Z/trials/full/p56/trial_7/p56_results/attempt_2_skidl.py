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
ext_clk = Net("EXT_CLK") # External 25MHz clock source

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# W5500 Ethernet Controller
u1 = Part("test", "W5500", footprint="test:W5500")

# Power Connections
u1[4, 8, 11, 15, 17, 21, 28] += vdd
u1[3, 9, 14, 16, 19, 29, 48] += gnd

# Decoupling capacitors for each VDD/AVDD pin
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd

# Internal 1.2V regulator bypass
c_1v2 = C_0805(value="10uF")
c_1v2[1] += u1[22]
c_1v2[2] += gnd

# Timeout capacitor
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

# Clocking - Fixing ERC errors
u1[30] += ext_clk # XI/CLKIN receives external clock
u1[31] += NC      # XO is unused when using external clock

# Configuration
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

u1[43, 44, 45] += gnd # PMODE 0,1,2 to GND
u1[37] += vdd         # RSTn tied high

# ESD Protection
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3, 8] += gnd
esd1[1] += txp_net
esd1[2] += txn_net
esd1[4] += rxp_net
esd1[5] += rxn_net
esd1[6, 7, 9, 10] += NC

# Mark all other unused pins as NC
u1[7] += NC
u1[12, 13] += NC
u1[18] += NC # VBG
u1[23] += NC # RSVD
u1[24, 25, 26, 27] += NC # LEDs
u1[36] += NC # INTn
u1[38, 39, 40, 41, 42] += NC # RSVD
u1[46, 47] += NC

ERC()
