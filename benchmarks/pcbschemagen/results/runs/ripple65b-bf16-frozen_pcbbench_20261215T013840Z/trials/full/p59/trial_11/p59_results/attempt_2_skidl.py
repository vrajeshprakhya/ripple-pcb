from skidl import *

# ---- Nets ----
vdd   = Net("VDD")
gnd   = Net("GND")
clk   = Net("CLK")
cke   = Net("CKE")
cs    = Net("CS")
ras   = Net("RAS")
cas   = Net("CAS")
we    = Net("WE")
ldqm  = Net("DQM")
udqm  = Net("UDQM")
bs0   = Net("BS0")
bs1   = Net("BS1")
a0,a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12 = [Net("A%d"%i) for i in range(13)]

dq = [Net("DATA%d"%i) for i in range(16)]

# ---- Templates ----
R_0805 = Part("test", "R", TEMPLATE, footprint="test:R_0805")
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# ---- SDRAM instantiation ----
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power supply pins
u1[1]  += vdd
u1[3]  += vdd
u1[9]  += vdd
u1[14] += vdd
u1[27] += vdd
u1[43] += vdd
u1[49] += vdd

# Ground pins
u1[6]  += gnd
u1[12] += gnd
u1[28] += gnd
u1[41] += gnd
u1[46] += gnd
u1[52] += gnd
u1[54] += gnd

# Control signals
u1[16] += we
u1[17] += cas
u1[18] += ras
u1[19] += cs
u1[20] += bs0
u1[21] += bs1
u1[37] += cke
u1[38] += clk

# Address bus
u1[22] += a10
u1[23] += a0
u1[24] += a1
u1[25] += a2
u1[26] += a3
u1[29] += a4
u1[30] += a5
u1[31] += a6
u1[32] += a7
u1[33] += a8
u1[34] += a9
u1[35] += a11
u1[36] += a12

# Data mask
u1[15] += ldqm
u1[39] += udqm

# Data bus (DQ0..DQ15)
u1[2]  += dq[0]
u1[4]  += dq[1]
u1[5]  += dq[2]
u1[7]  += dq[3]
u1[8]  += dq[4]
u1[10] += dq[5]
u1[11] += dq[6]
u1[13] += dq[7]
u1[42] += dq[8]
u1[44] += dq[9]
u1[45] += dq[10]
u1[47] += dq[11]
u1[48] += dq[12]
u1[50] += dq[13]
u1[51] += dq[14]
u1[53] += dq[15]

# NC pin
u1[40] += NC

# ---- Decoupling capacitors (100nF per supply pin pair) ----
c1  = C_0805(value="100nF"); c1[1] += vdd; c1[2] += gnd   # pin 1
c2  = C_0805(value="100nF"); c2[1] += vdd; c2[2] += gnd   # pin 3
c3  = C_0805(value="100nF"); c3[1] += vdd; c3[2] += gnd   # pin 9
c4  = C_0805(value="100nF"); c4[1] += vdd; c4[2] += gnd   # pin 14
c5  = C_0805(value="100nF"); c5[1] += vdd; c5[2] += gnd   # pin 27
c6  = C_0805(value="100nF"); c6[1] += vdd; c6[2] += gnd   # pin 43
c7  = C_0805(value="100nF"); c7[1] += vdd; c7[2] += gnd   # pin 49

# Bulk capacitance
c8  = C_0805(value="10uF"); c8[1] += vdd; c8[2] += gnd
c9  = C_0805(value="10uF"); c9[1] += vdd; c9[2] += gnd

ERC()
