from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
sclk_net = Net("SCLK")
mosi_net = Net("MOSI")
miso_net = Net("MISO")
cs_net = Net("CS")
txp_net = Net("TXP")
txn_net = Net("TXN")
rxp_net = Net("RXP")
rxn_net = Net("RXN")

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

# Decoupling Capacitors (100nF for each VDD/AVDD pin)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c_dec = C_0805(value="100nF")
    c_dec[1] += vdd
    c_dec[2] += gnd

# Internal Regulator Bypass (1.2V)
c_core = C_0805(value="10uF")
c_core[1] += u1[22]
c_core[2] += gnd

# Timeout Capacitor
c_to = C_0805(value="4.7uF") # Using 4.7uF as per requirement
c_to[1] += u1[20]
c_to[2] += gnd

# SPI Interface
u1[33] += sclk_net
u1[35] += mosi_net
u1[34] += miso_net
u1[32] += cs_net

# Ethernet PHY Interface
u1[2] += txp_net
u1[1] += txn_net
u1[6] += rxp_net
u1[5] += rxn_net

# ESD Protection
esd = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd[3, 8] += gnd
esd[1] += txp_net
esd[2] += txn_net
esd[4] += rxp_net
esd[5] += rxn_net
esd[6, 7, 9, 10] += NC

# Configuration
r_exres = R_0805(value="12k")
r_exres[1] += u1[10]
r_exres[2] += gnd

u1[43, 44, 45] += gnd  # PMODE 0,1,2 to GND for SPI mode
u1[37] += vdd          # RSTn pull-up

# Unused pins
u1[7] += NC    # DNC
u1[12, 13] += NC # NC
u1[18] += NC   # VBG
u1[23] += NC   # RSVD
u1[24, 25, 26, 27] += NC # LEDs
u1[30, 31] += NC # Clock (External crystal usually here)
u1[36] += NC   # INTn
u1[38, 39, 40, 41, 42] += NC # RSVD
u1[46, 47] += NC # NC

ERC()
