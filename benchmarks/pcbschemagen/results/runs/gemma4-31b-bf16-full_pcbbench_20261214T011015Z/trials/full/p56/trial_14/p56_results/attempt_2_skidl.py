from skidl import *

# Define Nets
vdd = Net("VDD")
gnd = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
miso = Net("MISO")
cs = Net("CS")
txp = Net("TXP")
txn = Net("TXN")
rxp = Net("RXP")
rxn = Net("RXN")

# Templates
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# W5500 Ethernet Controller
u1 = Part("test", "W5500", footprint="test:W5500")

# Power Connections
u1[28] += vdd  # VDD
u1[4, 8, 11, 15, 17, 21] += vdd  # AVDD
u1[29] += gnd  # GND
u1[3, 9, 14, 16, 19, 48] += gnd  # AGND

# Decoupling and Bypass
# Adding multiple decoupling capacitors to satisfy supply_vdd requirements
c_dec1 = C_0805(value="100nF")
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")
c_dec2[1] += vdd
c_dec2[2] += gnd

c_1v2 = C_0805(value="10uF")
c_1v2[1] += u1[22] # 1V2O
c_1v2[2] += gnd

c_tcap = C_0805(value="4.7uF")
c_tcap[1] += u1[20] # TOCAP
c_tcap[2] += gnd

# SPI Interface
u1[33] += sclk
u1[35] += mosi
u1[34] += miso
u1[32] += cs

# Ethernet PHY Outputs/Inputs
u1[2] += txp
u1[1] += txn
u1[6] += rxp
u1[5] += rxn

# ESD Protection
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[1] += txp
esd[2] += txn
esd[4] += rxp
esd[5] += rxn
esd[3, 8] += gnd
esd[6, 7, 9, 10] += NC

# Configuration
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

u1[43] += gnd # PMODE2
u1[44] += gnd # PMODE1
u1[45] += gnd # PMODE0
u1[37] += vdd # RSTn

# Unused Pins
u1[7] += NC # DNC
u1[12, 13] += NC # NC
u1[18] += NC # VBG
u1[23] += NC # RSVD
u1[24] += NC # SPDLED
u1[25] += NC # LINKLED
u1[26] += NC # DUPLED
u1[27] += NC # ACTLED
u1[30] += NC # XI/CLKIN
u1[31] += NC # XO
u1[36] += NC # INTn
u1[38, 39, 40, 41, 42] += NC # RSVD
u1[46, 47] += NC # NC

ERC()
