from skidl import *

# ---------------- Nets ----------------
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

# ---------------- Templates ----------------
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
L_0805 = Part("test", "L", TEMPLATE, footprint="test:L_0805")

# ---------------- W5500 ----------------
u1 = Part("test", "W5500", footprint="test:W5500")

# Power: AVDD pins -> VDD, AGND pins -> GND
u1[4]  += vdd
u1[3]  += gnd
u1[8]  += vdd
u1[9]  += gnd
u1[11] += vdd
u1[14] += gnd
u1[15] += vdd
u1[16] += gnd
u1[17] += vdd
u1[19] += gnd
u1[21] += vdd
u1[48] += gnd
u1[28] += vdd
u1[29] += gnd

# SPI interface
u1[32] += cs
u1[33] += sclk
u1[34] += miso
u1[35] += mosi

# Ethernet differential pins
u1[2] += txp_pre
u1[1] += txn_pre
u1[6] += rxp_pre
u1[5] += rxn_pre

# EXRES1: 12.4k to GND
r_exres = R_0805(value="12.4k")
u1[10] += r_exres[1]
r_exres[2] += gnd

# TOCAP: 4.7uF to GND
c_tocap = C_0805(value="4.7uF")
u1[20] += c_tocap[1]
c_tocap[2] += gnd

# 1V2O bypass: 10uF to GND
c_1v2o = C_0805(value="10uF")
u1[22] += c_1v2o[1]
c_1v2o[2] += gnd

# RSTn pull-up 10k
r_rst = R_0805(value="10k")
u1[37] += r_rst[2]
r_rst[1] += vdd

# CS pull-up 10k
r_cs = R_0805(value="10k")
u1[32] += r_cs[2]
r_cs[1] += vdd

# PMODE pins to GND (auto-negotiation)
u1[43] += gnd
u1[44] += gnd
u1[45] += gnd

# NC pins (only pins that physically exist on W5500)
u1[7]  += NC
u1[12] += NC
u1[13] += NC
u1[18] += NC
u1[23] += NC
u1[24] += NC
u1[25] += NC
u1[26] += NC
u1[27] += NC
u1[30] += NC
u1[31] += NC
u1[36] += NC
u1[38] += NC
u1[39] += NC
u1[40] += NC
u1[41] += NC
u1[42] += NC
u1[46] += NC
u1[47] += NC

# ---------------- Decoupling (100nF per supply pin) ----------------
c_d1 = C_0805(value="100nF"); c_d1[1] += vdd; c_d1[2] += gnd
c_d2 = C_0805(value="100nF"); c_d2[1] += vdd; c_d2[2] += gnd
c_d3 = C_0805(value="100nF"); c_d3[1] += vdd; c_d3[2] += gnd
c_d4 = C_0805(value="100nF"); c_d4[1] += vdd; c_d4[2] += gnd
c_d5 = C_0805(value="100nF"); c_d5[1] += vdd; c_d5[2] += gnd
c_d6 = C_0805(value="100nF"); c_d6[1] += vdd; c_d6[2] += gnd
c_d7 = C_0805(value="100nF"); c_d7[1] += vdd; c_d7[2] += gnd

# ---------------- Magnetic interface (common-mode chokes) ----------------
l_txp = L_0805(value="100uH")
l_txn = L_0805(value="100uH")
l_rxp = L_0805(value="100uH")
l_rxn = L_0805(value="100uH")

# TX path: W5500 -> choke -> ESD -> output
u1[2] += l_txp[1]
l_txp[2] += esd1[1]   # D1+
esd1[1] += txp

u1[1] += l_txn[1]
l_txn[2] += esd1[2]   # D1-
esd1[2] += txn

# RX path: W5500 -> choke -> ESD -> output
u1[6] += l_rxp[1]
l_rxp[2] += esd1[4]   # D2+
esd1[4] += rxp

u1[5] += l_rxn[1]
l_rxn[2] += esd1[5]   # D2-
esd1[5] += rxn

# ---------------- ESD protection ----------------
esd1 = Part("test", "TPD4E05U06", footprint="test:TPD4E05U06")
esd1[3] += gnd
esd1[8] += gnd
esd1[6] += NC
esd1[7] += NC
esd1[9] += NC
esd1[10] += NC

ERC()
