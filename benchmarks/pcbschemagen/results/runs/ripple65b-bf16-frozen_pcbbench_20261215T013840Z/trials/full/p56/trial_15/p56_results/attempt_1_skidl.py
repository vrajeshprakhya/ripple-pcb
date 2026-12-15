from skidl import *

# ============================================================
# Nets
# ============================================================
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

# ============================================================
# Templates
# ============================================================
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ============================================================
# W5500 Ethernet Controller
# ============================================================
u1 = Part("test", "W5500", footprint="test:W5500")

# Ethernet differential pins
u1[1]  += txn    # TXN
u1[2]  += txp    # TXP
u1[5]  += rxn    # RXN
u1[6]  += rxp    # RXP

# Analog / digital power and ground
u1[3]  += gnd    # AGND
u1[4]  += vdd    # AVDD
u1[8]  += vdd    # AVDD
u1[9]  += gnd    # AGND
u1[11] += vdd    # AVDD
u1[14] += gnd    # AGND
u1[15] += vdd    # AVDD
u1[16] += gnd    # AGND
u1[17] += vdd    # AVDD
u1[19] += gnd    # AGND
u1[21] += vdd    # AVDD
u1[28] += vdd    # VDD
u1[29] += gnd    # GND
u1[48] += gnd    # AGND

# EXRES1 external reference resistor
u1[10] += r_exres[1]

# VBG bypass capacitor
u1[18] += c_vbg[1]

# TOCAP timeout capacitor
u1[20] += c_tocap[1]

# 1V2O internal regulator bypass capacitor
u1[22] += c_1v2o[1]

# SPI interface
u1[32] += cs     # SCSn (active low)
u1[33] += sclk   # SCLK
u1[34] += miso   # MISO
u1[35] += mosi   # MOSI

# PHY mode configuration: 100 Mbps
u1[43] += vdd    # PMODE2
u1[44] += gnd    # PMODE1
u1[45] += gnd    # PMODE0

# Unused / reserved pins
u1[7]  += NC     # DNC
u1[12] += NC     # NC
u1[13] += NC     # NC
u1[23] += NC     # RSVD
u1[24] += NC     # SPDLED
u1[25] += NC     # LINKLED
u1[26] += NC     # DUPLED
u1[27] += NC     # ACTLED
u1[30] += NC     # XI/CLKIN
u1[31] += NC     # XO
u1[36] += NC     # INTn
u1[37] += NC     # RSTn
u1[38] += NC     # RSVD
u1[39] += NC     # RSVD
u1[40] += NC     # RSVD
u1[41] += NC     # RSVD
u1[42] += NC     # RSVD
u1[46] += NC     # NC
u1[47] += NC     # NC

# ============================================================
# EXRES1: 12k resistor to GND
# ============================================================
r_exres = R_0805(value="12k")
r_exres[2] += gnd

# ============================================================
# VBG bypass: 10uF to GND
# ============================================================
c_vbg = C_0805(value="10uF")
c_vbg[2] += gnd

# ============================================================
# TOCAP: 4.7uF to GND
# ============================================================
c_tocap = C_0805(value="4.7uF")
c_tocap[2] += gnd

# ============================================================
# 1V2O bypass: 10uF to GND
# ============================================================
c_1v2o = C_0805(value="10uF")
c_1v2o[2] += gnd

# ============================================================
# Decoupling capacitors (100nF between VDD and GND)
# ============================================================
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

# ============================================================
# ESD Protection (TPD4E05U06)
#   Channel 1: D1+/D1- -> TXP/TXN
#   Channel 2: D2+/D2- -> RXP/RXN
# ============================================================
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")

u2[1] += txp    # D1+
u2[2] += txn    # D1-
u2[3] += gnd    # GND
u2[4] += rxp    # D2+
u2[5] += rxn    # D2-
u2[6] += NC     # NC
u2[7] += NC     # NC
u2[8] += gnd    # GND
u2[9] += NC     # NC
u2[10] += NC    # NC

ERC()
