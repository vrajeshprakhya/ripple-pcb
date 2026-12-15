from skidl import *

# ---------- Nets ----------
vdd  = Net("VDD")
gnd  = Net("GND")
clk  = Net("CLK")
cke  = Net("CKE")
cs   = Net("CS")
ras  = Net("RAS")
cas  = Net("CAS")
we   = Net("WE")
dqm  = Net("DQM")
bs0  = Net("BS0")
bs1  = Net("BS1")

# Address bus (13 lines: A0-A9, A11, A12)
addr = [Net(f"ADDR{i}") for i in range(13)]

# Data bus (16 lines, bidirectional)
data = [Net(f"DATA{i}") for i in range(16)]

# ---------- SDRAM IC ----------
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power: VDD pins -> VDD rail
u1[1]  += vdd
u1[14] += vdd
u1[27] += vdd

# Power: VDDQ pins -> VDD rail
u1[3]  += vdd
u1[9]  += vdd
u1[43] += vdd
u1[49] += vdd

# Ground: VSS pins -> GND
u1[28] += gnd
u1[41] += gnd
u1[54] += gnd

# Ground: VSSQ pins -> GND
u1[6]  += gnd
u1[12] += gnd
u1[46] += gnd
u1[52] += gnd

# NC pin
u1[40] += NC

# Control signals
u1[38] += clk
u1[37] += cke
u1[19] += cs
u1[18] += ras
u1[17] += cas
u1[16] += we

# Data mask (both byte masks driven by DQM input)
u1[15] += dqm   # LDQM
u1[39] += dqm   # UDQM

# Bank select
u1[20] += bs0
u1[21] += bs1

# Address bus
u1[22] += addr[10]  # A10 / AP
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

# Data bus (lower byte DQ0-DQ7)
u1[2]  += data[0]
u1[4]  += data[1]
u1[5]  += data[2]
u1[7]  += data[3]
u1[8]  += data[4]
u1[10] += data[5]
u1[11] += data[6]
u1[13] += data[7]

# Data bus (upper byte DQ8-DQ15)
u1[42] += data[8]
u1[44] += data[9]
u1[45] += data[10]
u1[47] += data[11]
u1[48] += data[12]
u1[50] += data[13]
u1[51] += data[14]
u1[53] += data[15]

# ---------- Decoupling: 100nF per VDD/VDDQ pin ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

for _ in range(7):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

ERC()
