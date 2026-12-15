from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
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

# ---------------------------------------------------------------
# Templates
# ---------------------------------------------------------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---------------------------------------------------------------
# W5500 Ethernet controller
# ---------------------------------------------------------------
u1 = Part("test", "W5500", footprint="test:W5500")

# ---------------------------------------------------------------
# External passives for W5500
# ---------------------------------------------------------------
# EXRES1 (pin 10): 12.4k to GND -> use 12k
r_exres = R_0805(value="12k")
r_exres[1] += u1[10]
r_exres[2] += gnd

# TOCAP (pin 20): 4.7uF to GND -> use 10uF
c_tocap = C_0805(value="10uF")
c_tocap[1] += u1[20]
c_tocap[2] += gnd

# VBG (pin 18): bypass with 10uF to GND
c_vbg = C_0805(value="10uF")
c_vbg[1] += u1[18]
c_vbg[2] += gnd

# 1V2O (pin 22): bypass internal 1.2V regulator with 10uF to GND
c_1v2o = C_0805(value="10uF")
c_1v2o[1] += u1[22]
c_1v2o[2] += gnd

# ---------------------------------------------------------------
# Decoupling capacitors (100nF per IC)
# ---------------------------------------------------------------
c_dec1 = C_0805(value="100nF")   # W5500 decoupling
c_dec1[1] += vdd
c_dec1[2] += gnd

c_dec2 = C_0805(value="100nF")   # TPD4E05U06 decoupling
c_dec2[1] += vdd
c_dec2[2] += gnd

# ---------------------------------------------------------------
# Magnetic interface transformer (PQ5050)
# ---------------------------------------------------------------
t1 = Part("test", "transformer_PQ5050", footprint="test:transformer_PQ5050")
t1[1, 2, 3]  += txp          # Pri_1
t1[4, 5, 6]  += txn          # Pri_2
t1[7, 8, 9]  += rxn          # Sec_1
t1[10, 11, 12] += rxp        # Sec_2

# ---------------------------------------------------------------
# ESD protection (TPD4E05U06) on TX differential pair
# ---------------------------------------------------------------
u2 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
u2[1] += txp                 # D1+
u2[2] += txn                 # D1-
u2[3] += gnd                 # GND
u2[4] += NC                  # D2+ unused
u2[5] += NC                  # D2- unused
u2[6] += NC
u2[7] += NC
u2[8] += gnd                 # GND
u2[9] += NC
u2[10] += NC

# ---------------------------------------------------------------
# W5500 pin connections (by pin number)
# ---------------------------------------------------------------
u1[1]  += txn                # TXN
u1[2]  += txp                # TXP
u1[3]  += gnd                # AGND
u1[4]  += vdd                # AVDD
u1[5]  += rxn                # RXN
u1[6]  += rxp                # RXP
u1[7]  += NC                 # DNC
u1[8]  += vdd                # AVDD
u1[9]  += gnd                # AGND
u1[10] += r_exres[1]         # EXRES1
u1[11] += vdd                # AVDD
u1[12] += NC                 # NC
u1[13] += NC                 # NC
u1[14] += gnd                # AGND
u1[15] += vdd                # AVDD
u1[16] += gnd                # AGND
u1[17] += vdd                # AVDD
u1[18] += c_vbg[1]           # VBG
u1[19] += gnd                # AGND
u1[20] += c_tocap[1]         # TOCAP
u1[21] += vdd                # AVDD
u1[22] += c_1v2o[1]          # 1V2O
u1[23] += NC                 # RSVD
u1[24] += NC                 # SPDLED
u1[25] += NC                 # LINKLED
u1[26] += NC                 # DUPLED
u1[27] += NC                 # ACTLED
u1[28] += vdd                # VDD
u1[29] += gnd                # GND
u1[30] += NC                 # XI/CLKIN (no crystal in this design)
u1[31] += NC                 # XO
u1[32] += cs                 # SCSn
u1[33] += sclk               # SCLK
u1[34] += miso               # MISO
u1[35] += mosi               # MOSI
u1[36] += NC                 # INTn
u1[37] += NC                 # RSTn
u1[38] += NC                 # RSVD
u1[39] += NC                 # RSVD
u1[40] += NC                 # RSVD
u1[41] += NC                 # RSVD
u1[42] += NC                 # RSVD
u1[43] += NC                 # PMODE2
u1[44] += NC                 # PMODE1
u1[45] += NC                 # PMODE0
u1[46] += NC                 # NC
u1[47] += NC                 # NC
u1[48] += gnd                # AGND

ERC()
