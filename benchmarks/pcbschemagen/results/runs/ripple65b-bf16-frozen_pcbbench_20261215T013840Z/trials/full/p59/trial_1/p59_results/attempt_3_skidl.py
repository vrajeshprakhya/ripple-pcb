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

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Connect power pins (VDD and VDDQ to VDD net)
u1[1] += vdd
u1[3] += vdd
u1[9] += vdd
u1[14] += vdd
u1[27] += vdd
u1[43] += vdd
u1[49] += vdd

# Connect ground pins (VSS and VSSQ to GND net)
u1[6] += gnd
u1[12] += gnd
u1[28] += gnd
u1[41] += gnd
u1[46] += gnd
u1[52] += gnd
u1[54] += gnd

# Connect control signals
u1[16] += we
u1[17] += cas
u1[18] += ras
u1[19] += cs
u1[37] += cke
u1[38] += clk
u1[15] += dqm
u1[39] += dqm

# Connect address bus (all address pins to ADDR net)
u1[20] += addr
u1[21] += addr
u1[22] += addr
u1[23] += addr
u1[24] += addr
u1[25] += addr
u1[26] += addr
u1[29] += addr
u1[30] += addr
u1[31] += addr
u1[32] += addr
u1[33] += addr
u1[34] += addr
u1[35] += addr
u1[36] += addr

# Connect data bus (all data pins to DATA net)
u1[2] += data
u1[4] += data
u1[5] += data
u1[7] += data
u1[8] += data
u1[10] += data
u1[11] += data
u1[13] += data
u1[42] += data
u1[44] += data
u1[45] += data
u1[47] += data
u1[48] += data
u1[50] += data
u1[51] += data
u1[53] += data

# Mark unused pin as NC
u1[40] += NC

# Decoupling capacitors 100nF between VDD and GND (two required)
c1 = Part("test", "C", value="100nF", footprint="test:C_0805")
c1[1] += vdd
c1[2] += gnd

c2 = Part("test", "C", value="100nF", footprint="test:C_0805")
c2[1] += vdd
c2[2] += gnd

ERC()
