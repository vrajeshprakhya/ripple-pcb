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
u1[4, 8, 11, 15, 17, 21] += vdd  # AVDD pins
u1[28] += vdd                    # VDD pin
u1[3, 9, 14, 16, 19, 29, 48] += gnd # AGND and GND pins

# Decoupling Capacitors (100nF for each supply pin)
for pin in [4, 8, 11, 15, 17, 21, 28]:
    c = C_0805(value="100nF")
    c[1] += vdd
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
# EXRES1: 12.4k to GND
r_exres = R_0805(value="12.4k")
r_exres[1] += u1[10]
r_exres[2] += gnd

# PMODE pins to GND for SPI mode
u1[43, 44, 45] += gnd

# Reset pin to VDD
u1[37] += vdd

# Unused/Reserved pins - Explicitly mark all existing unused pins as NC
u1[7] += NC   # DNC
u1[12, 13] += NC # NC
u1[18] += NC  # VBG
u1[23, 38, 39, 40, 41, 42] += NC # RSVD
u1[24, 25, 26, 27] += NC # LEDs
u1[30, 31] += NC # Clock
u1[36] += NC  # INTn
u1[46, 47] += NC # NC pins (Fixed ERC error)

ERC()
