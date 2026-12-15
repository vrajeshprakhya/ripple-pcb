from skidl import *

# Power and control nets
vdd = Net("VDD")
gnd = Net("GND")
clk = Net("CLK")
cke = Net("CKE")
cs  = Net("CS")
ras = Net("RAS")
cas = Net("CAS")
we  = Net("WE")
dqm = Net("DQM")

# Buses
addr = Bus("ADDR", 13)
data = Bus("DATA", 16)

# SDRAM IC
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power connections
u1[1]  += vdd   # VDD
u1[3]  += vdd   # VDDQ
u1[9]  += vdd   # VDDQ
u1[14] += vdd   # VDD
u1[27] += vdd   # VDD
u1[43] += vdd   # VDDQ
u1[49] += vdd   # VDDQ

u1[6]  += gnd   # VSSQ
u1[12] += gnd   # VSSQ
u1[28] += gnd   # VSS
u1[41] += gnd   # VSS
u1[46] += gnd   # VSSQ
u1[52] += gnd   # VSSQ
u1[54] += gnd   # VSS

# Control signals
u1[16] += we    # ~WE
u1[17] += cas   # ~CAS
u1[18] += ras   # ~RAS
u1[19] += cs    # ~CS
u1[37] += cke   # CKE
u1[38] += clk   # CLK
u1[15] += dqm   # LDQM
u1[39] += dqm   # UDQM

# Address bus
u1[22] += addr[10]  # A10/AP
u1[23] += addr[0]   # A0
u1[24] += addr[1]   # A1
u1[25] += addr[2]   # A2
u1[26] += addr[3]   # A3
u1[29] += addr[4]   # A4
u1[30] += addr[5]   # A5
u1[31] += addr[6]   # A6
u1[32] += addr[7]   # A7
u1[33] += addr[8]   # A8
u1[34] += addr[9]   # A9
u1[35] += addr[11]  # A11
u1[36] += addr[12]  # A12

# Data bus
u1[2]  += data[0]   # DQ0
u1[4]  += data[1]   # DQ1
u1[5]  += data[2]   # DQ2
u1[7]  += data[3]   # DQ3
u1[8]  += data[4]   # DQ4
u1[10] += data[5]   # DQ5
u1[11] += data[6]   # DQ6
u1[13] += data[7]   # DQ7
u1[42] += data[8]   # DQ8
u1[44] += data[9]   # DQ9
u1[45] += data[10]  # DQ10
u1[47] += data[11]  # DQ11
u1[48] += data[12]  # DQ12
u1[50] += data[13]  # DQ13
u1[51] += data[14]  # DQ14
u1[53] += data[15]  # DQ15

# Unused pins
u1[20] += NC  # BS0
u1[21] += NC  # BS1
u1[40] += NC  # NC

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")

c1[1] += vdd
c1[2] += gnd
c2[1] += vdd
c2[2] += gnd
c3[1] += vdd
c3[2] += gnd
c4[1] += vdd
c4[2] += gnd

ERC()
