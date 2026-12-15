from skidl import *

# ==================== Nets ====================
vdd  = Net("VDD")
gnd  = Net("GND")
sclk = Net("SCLK")
mosi = Net("MOSI")
cs   = Net("CS")
miso = Net("MISO")
txp  = Net("TXP")
txn  = Net("TXN")
rxp  = Net("RXP")
rxn  = Net("RXN")

# ==================== Templates ====================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ==================== Parts ====================
u1 = Part("test", "W5500", footprint="test:W5500")
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

r1 = R_0805(value="10k")      # RSTn pull-up
r2 = R_0805(value="12.4k")    # EXRES1 to GND

c1 = C_0805(value="4.7uF")    # TOCAP
c2 = C_0805(value="10uF")     # 1V2O bypass
c3 = C_0805(value="100nF")    # W5500 decoupling
c4 = C_0805(value="100nF")    # TPD4E05U06 decoupling

# ==================== W5500 power ====================
# AVDD (analog supply) pins
for pin in [4, 8, 11, 15, 17, 21]:
    u1[pin] += vdd
# Digital VDD
u1[28] += vdd
# AGND pins
for pin in [3, 9, 14, 16, 19, 48]:
    u1[pin] += gnd
# Digital GND
u1[29] += gnd

# ==================== W5500 Ethernet PHY ====================
u1[1] += txn   # TXN
u1[2] += txp   # TXP
u1[5] += rxn   # RXN
u1[6] += rxp   # RXP

# ==================== W5500 SPI ====================
u1[32] += cs     # SCSn (active low)
u1[33] += sclk   # SCLK
u1[34] += miso   # MISO
u1[35] += mosi   # MOSI

# ==================== W5500 control / misc ====================
u1[30] += NC     # XI/CLKIN (no 25 MHz source in BOM)
u1[31] += NC     # XO
u1[36] += NC     # INTn
u1[37] += r1[1]  # RSTn pull-up
u1[18] += NC     # VBG
u1[24] += NC     # SPDLED
u1[25] += NC     # LINKLED
u1[26] += NC     # DUPLED
u1[27] += NC     # ACTLED

# Internal reference / bypass
u1[10] += r2[1]  # EXRES1
u1[20] += c1[1]  # TOCAP
u1[22] += c2[1]  # 1V2O

# PHY mode: default 10/100 Mbps
u1[43] += gnd    # PMODE2
u1[44] += gnd    # PMODE1
u1[45] += gnd    # PMODE0

# DNC / NC / RSVD pins
for pin in [7, 12, 13, 23, 38, 39, 40, 41, 42, 46, 47]:
    u1[pin] += NC

# ==================== ESD protection (TPD4E05U06) ====================
u2[1] += u1[2]   # D1+ <- TXP from W5500
u2[2] += u1[1]   # D1- <- TXN from W5500
u2[4] += u1[6]   # D2+ <- RXP from W5500
u2[5] += u1[5]   # D2- <- RXN from W5500
u2[3] += gnd     # GND
u2[8] += gnd     # GND
u2[6] += NC
u2[7] += NC
u2[9] += NC
u2[10] += NC

# External-facing protected nodes (to RJ45 magnetics)
u2[1] += txp
u2[2] += txn
u2[4] += rxp
u2[5] += rxn

# ==================== Passives ====================
# RSTn pull-up to VDD
r1[2] += vdd

# EXRES1 to GND
r2[2] += gnd

# TOCAP to GND
c1[2] += gnd

# 1V2O bypass to GND
c2[2] += gnd

# ==================== Decoupling ====================
c3[1] += vdd
c3[2] += gnd

c4[1] += vdd
c4[2] += gnd

ERC()
