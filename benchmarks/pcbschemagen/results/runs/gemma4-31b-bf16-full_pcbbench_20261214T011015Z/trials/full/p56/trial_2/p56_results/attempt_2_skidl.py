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
clk_in_net = Net("CLK_IN") # External clock source

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# W5500 Controller
u1 = Part("test", "W5500", footprint="test:W5500")

# Power Connections
u1[4, 8, 11, 15, 17, 21] += vdd  # AVDD
u1[28] += vdd                    # VDD
u1[3, 9, 14, 16, 19, 29, 48] += gnd # AGND and GND

# Decoupling Capacitors (100nF for each VDD/AVDD group)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c_dec = C_0805(value="100nF")
    u1[pin] += c_dec[1]
    c_dec[2] += gnd

# Internal Regulator and Timeout Caps
c_1v2 = C_0805(value="10uF")
u1[22] += c_1v2[1]
c_1v2[2] += gnd

c_tcap = C_0805(value="4.7uF")
u1[20] += c_tcap[1]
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

# PHY Configuration
r_exres = R_0805(value="12k")
u1[10] += r_exres[1]
r_exres[2] += gnd

u1[43] += gnd # PMODE2
u1[44] += gnd # PMODE1
u1[45] += gnd # PMODE0
u1[37] += vdd # RSTn

# Clock Connections (Fixing ERC errors)
u1[30] += clk_in_net # XI/CLKIN connected to clock source
u1[31] += NC         # XO marked NC for external clock mode

# ESD Protection
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3, 8] += gnd
esd1[1] += txp_net
esd1[2] += txn_net
esd1[4] += rxp_net
esd1[5] += rxn_net
esd1[6, 7, 9, 10] += NC

# Unused Pins
u1[7] += NC    # DNC
u1[12, 13] += NC # NC
u1[18] += NC   # VBG
u1[23] += NC   # RSVD
u1[24] += NC   # SPDLED
u1[25] += NC   # LINKLED
u1[26] += NC   # DUPLED
u1[27] += NC   # ACTLED
u1[36] += NC   # INTn
u1[38, 39, 40, 41, 42] += NC # RSVD
u1[46, 47] += NC # NC

ERC()
