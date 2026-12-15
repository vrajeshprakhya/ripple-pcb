from skidl import *

# Define nets
VDD  = Net("VDD")
GND  = Net("GND")
CLK  = Net("CLK")
CKE  = Net("CKE")
CS   = Net("CS")
RAS  = Net("RAS")
CAS  = Net("CAS")
WE   = Net("WE")
DQM  = Net("DQM")
ADDR = Net("ADDR")
DATA = Net("DATA")

# Instantiate SDRAM IC
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# ---- Power pins ----
u1[1]  += VDD          # VDD
u1[3]  += VDD          # VDDQ
u1[6]  += GND          # VSSQ
u1[9]  += VDD          # VDDQ
u1[12] += GND          # VSSQ
u1[14] += VDD          # VDD
u1[27] += VDD          # VDD
u1[28] += GND          # VSS
u1[41] += GND          # VSS
u1[43] += VDD          # VDDQ
u1[46] += GND          # VSSQ
u1[49] += VDD          # VDDQ
u1[52] += GND          # VSSQ
u1[54] += GND          # VSS

# ---- Control pins ----
u1[16] += WE           # ~WE
u1[17] += CAS          # ~CAS
u1[18] += RAS          # ~RAS
u1[19] += CS           # ~CS
u1[37] += CKE          # CKE
u1[38] += CLK          # CLK

# ---- Data mask pins ----
u1[15] += DQM          # LDQM
u1[39] += DQM          # UDQM

# ---- Address / bank pins ----
u1[20] += ADDR         # BS0
u1[21] += ADDR         # BS1
u1[22] += ADDR         # A10/AP
u1[23] += ADDR         # A0
u1[24] += ADDR         # A1
u1[25] += ADDR         # A2
u1[26] += ADDR         # A3
u1[29] += ADDR         # A4
u1[30] += ADDR         # A5
u1[31] += ADDR         # A6
u1[32] += ADDR         # A7
u1[33] += ADDR         # A8
u1[34] += ADDR         # A9
u1[35] += ADDR         # A11
u1[36] += ADDR         # A12

# ---- Data bus pins (DQ0..DQ15) ----
u1[2]  += DATA         # DQ0
u1[4]  += DATA         # DQ1
u1[5]  += DATA         # DQ2
u1[7]  += DATA         # DQ3
u1[8]  += DATA         # DQ4
u1[10] += DATA         # DQ5
u1[11] += DATA         # DQ6
u1[13] += DATA         # DQ7
u1[42] += DATA         # DQ8
u1[44] += DATA         # DQ9
u1[45] += DATA         # DQ10
u1[47] += DATA         # DQ11
u1[48] += DATA         # DQ12
u1[50] += DATA         # DQ13
u1[51] += DATA         # DQ14
u1[53] += DATA         # DQ15

# ---- Unused pin ----
u1[40] += NC           # NC

# ---- Decoupling: 100nF caps between VDD and GND ----
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")
c1[1] += VDD
c1[2] += GND

c2 = C_0805(value="100nF")
c2[1] += VDD
c2[2] += GND

c3 = C_0805(value="100nF")
c3[1] += VDD
c3[2] += GND

c4 = C_0805(value="100nF")
c4[1] += VDD
c4[2] += GND

ERC()
