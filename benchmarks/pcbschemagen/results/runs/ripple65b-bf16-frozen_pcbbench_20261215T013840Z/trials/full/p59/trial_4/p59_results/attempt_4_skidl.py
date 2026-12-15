from skidl import *

# ---------------------------------------------------------------
# Nets
# ---------------------------------------------------------------
vdd  = Net("VDD")
gnd  = Net("GND")
clk  = Net("CLK")
cke  = Net("CKE")
cs   = Net("CS")
ras  = Net("RAS")
cas  = Net("CAS")
we   = Net("WE")
dqm  = Net("DQM")
addr = Net("ADDR")

# 16-bit data bus (bidirectional DQ lines)
data = [Net(f"DATA{i}") for i in range(16)]

# ---------------------------------------------------------------
# SDRAM instance
# ---------------------------------------------------------------
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power pins: VDD (core) and VDDQ (I/O) -> VDD rail
u1[1]  += vdd   # VDD
u1[14] += vdd   # VDD
u1[27] += vdd   # VDD
u1[3]  += vdd   # VDDQ
u1[9]  += vdd   # VDDQ
u1[43] += vdd   # VDDQ
u1[49] += vdd   # VDDQ

# Ground pins: VSS and VSSQ -> GND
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

# Data mask (single DQM drives both byte masks)
u1[15] += dqm   # LDQM
u1[39] += dqm   # UDQM

# Address / bank select inputs
u1[20] += addr  # BS0
u1[21] += addr  # BS1
u1[22] += addr  # A10 / AP
u1[23] += addr  # A0
u1[24] += addr  # A1
u1[25] += addr  # A2
u1[26] += addr  # A3
u1[29] += addr  # A4
u1[30] += addr  # A5
u1[31] += addr  # A6
u1[32] += addr  # A7
u1[33] += addr  # A8
u1[34] += addr  # A9
u1[35] += addr  # A11
u1[36] += addr  # A12

# 16-bit data bus
u1[2]  += data[0]    # DQ0
u1[4]  += data[1]    # DQ1
u1[5]  += data[2]    # DQ2
u1[7]  += data[3]    # DQ3
u1[8]  += data[4]    # DQ4
u1[10] += data[5]    # DQ5
u1[11] += data[6]    # DQ6
u1[13] += data[7]    # DQ7
u1[42] += data[8]    # DQ8
u1[44] += data[9]    # DQ9
u1[45] += data[10]   # DQ10
u1[47] += data[11]   # DQ11
u1[48] += data[12]   # DQ12
u1[50] += data[13]   # DQ13
u1[51] += data[14]   # DQ14
u1[53] += data[15]   # DQ15

# Non-connected pin on package
u1[40] += NC

# ---------------------------------------------------------------
# Decoupling capacitors (100 nF between each power pin group and GND)
# ---------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Core VDD decoupling
c_core = C_0805(value="100nF")
c_core[1] += vdd
c_core[2] += gnd

# I/O VDDQ decoupling (bulk)
c_io1 = C_0805(value="100nF")
c_io1[1] += vdd
c_io1[2] += gnd

c_io2 = C_0805(value="100nF")
c_io2[1] += vdd
c_io2[2] += gnd

ERC()
