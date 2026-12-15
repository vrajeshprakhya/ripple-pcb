from skidl import *

# Nets
vdd = Net("VDD")
gnd = Net("GND")
clk = Net("CLK")
cke = Net("CKE")
cs = Net("CS")
ras = Net("RAS")
cas = Net("CAS")
we = Net("WE")
dqm = Net("DQM")
addr = Net("ADDR")
data = Net("DATA")

# IC
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Connect IC pins
u1[1] += vdd
u1[2] += data
u1[3] += vdd
u1[4] += data
u1[5] += data
u1[6] += gnd
u1[7] += data
u1[8] += data
u1[9] += vdd
u1[10] += data
u1[11] += data
u1[12] += gnd
u1[13] += data
u1[14] += vdd
u1[15] += dqm
u1[16] += we
u1[17] += cas
u1[18] += ras
u1[19] += cs
u1[20] += gnd
u1[21] += gnd
u1[22] += addr
u1[23] += addr
u1[24] += addr
u1[25] += addr
u1[26] += addr
u1[27] += vdd
u1[28] += gnd
u1[29] += addr
u1[30] += addr
u1[31] += addr
u1[32] += addr
u1[33] += addr
u1[34] += addr
u1[35] += addr
u1[36] += addr
u1[37] += cke
u1[38] += clk
u1[39] += dqm
u1[40] += NC
u1[41] += gnd
u1[42] += data
u1[43] += vdd
u1[44] += data
u1[45] += data
u1[46] += gnd
u1[47] += data
u1[48] += data
u1[49] += vdd
u1[50] += data
u1[51] += data
u1[52] += gnd
u1[53] += data
u1[54] += gnd

# Decoupling capacitors: 100nF between VDD and GND for each power pin
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# VDD pins: 1, 14, 27
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

# VDDQ pins: 3, 9, 43, 49
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vdd
c5[2] += gnd

c6 = C_0805(value="100nF")
c6[1] += vdd
c6[2] += gnd

c7 = C_0805(value="100nF")
c7[1] += vdd
c7[2] += gnd

ERC()
