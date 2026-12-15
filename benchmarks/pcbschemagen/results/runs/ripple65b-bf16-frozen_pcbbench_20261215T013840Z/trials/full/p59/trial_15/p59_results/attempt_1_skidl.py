from skidl import *

# Define power and control nets
vdd = Net("VDD")
gnd = Net("GND")
clk = Net("CLK")
cke = Net("CKE")
cs  = Net("CS")
ras = Net("RAS")
cas = Net("CAS")
we  = Net("WE")

# Define buses
dqm  = Bus("DQM", 2)    # LDQM, UDQM
addr = Bus("ADDR", 13)  # A0..A12 (A10/AP as bit 10)
data = Bus("DATA", 16)  # DQ0..DQ15

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power connections
u1[1]  += vdd   # VDD
u1[14] += vdd   # VDD
u1[27] += vdd   # VDD
u1[3]  += vdd   # VDDQ
u1[9]  += vdd   # VDDQ
u1[43] += vdd   # VDDQ
u1[49] += vdd   # VDDQ

u1[28] += gnd   # VSS
u1[41] += gnd   # VSS
u1[54] += gnd   # VSS
u1[6]  += gnd   # VSSQ
u1[12] += gnd   # VSSQ
u1[46] += gnd   # VSSQ
u1[52] += gnd   # VSSQ

# Data bus connections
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

# Address bus connections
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
u1[22] += addr[10]  # A10/AP
u1[35] += addr[11]  # A11
u1[36] += addr[12]  # A12

# Control signal connections
u1[38] += clk       # CLK
u1[37] += cke       # CKE
u1[19] += cs        # CS
u1[18] += ras       # RAS
u1[17] += cas       # CAS
u1[16] += we        # WE
u1[15] += dqm[0]    # LDQM
u1[39] += dqm[1]    # UDQM

# Bank select tied to GND (bank 0)
u1[20] += gnd       # BS0
u1[21] += gnd       # BS1

# No-connect pin
u1[40] += NC

# Decoupling capacitors (100nF) for each VDD/VDDQ pin
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")

c1[1] += u1[1]   # VDD pin 1
c1[2] += gnd
c2[1] += u1[14]  # VDD pin 14
c2[2] += gnd
c3[1] += u1[27]  # VDD pin 27
c3[2] += gnd
c4[1] += u1[3]   # VDDQ pin 3
c4[2] += gnd
c5[1] += u1[9]   # VDDQ pin 9
c5[2] += gnd
c6[1] += u1[43]  # VDDQ pin 43
c6[2] += gnd
c7[1] += u1[49]  # VDDQ pin 49
c7[2] += gnd

ERC()
