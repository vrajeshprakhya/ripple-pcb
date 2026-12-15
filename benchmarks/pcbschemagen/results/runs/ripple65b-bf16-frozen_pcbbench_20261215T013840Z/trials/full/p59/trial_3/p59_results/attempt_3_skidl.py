from skidl import *

# Define nets
VDD = Net("VDD")
GND = Net("GND")
CLK = Net("CLK")
CKE = Net("CKE")
CS = Net("CS")
RAS = Net("RAS")
CAS = Net("CAS")
WE = Net("WE")
DQM = Net("DQM")
ADDR = Net("ADDR")
DATA = Net("DATA")

# Instantiate SDRAM IC
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Connect core VDD pins (1, 14, 27)
u1[1] += VDD
u1[14] += VDD
u1[27] += VDD

# Connect VDDQ I/O supply pins (3, 9, 43, 49)
u1[3] += VDD
u1[9] += VDD
u1[43] += VDD
u1[49] += VDD

# Connect ground pins
u1[6] += GND
u1[12] += GND
u1[28] += GND
u1[41] += GND
u1[46] += GND
u1[52] += GND
u1[54] += GND

# Connect data pins
u1[2] += DATA   # DQ0
u1[4] += DATA   # DQ1
u1[5] += DATA   # DQ2
u1[7] += DATA   # DQ3
u1[8] += DATA   # DQ4
u1[10] += DATA  # DQ5
u1[11] += DATA  # DQ6
u1[13] += DATA  # DQ7
u1[42] += DATA  # DQ8
u1[44] += DATA  # DQ9
u1[45] += DATA  # DQ10
u1[47] += DATA  # DQ11
u1[48] += DATA  # DQ12
u1[50] += DATA  # DQ13
u1[51] += DATA  # DQ14
u1[53] += DATA  # DQ15

# Connect control pins
u1[15] += DQM   # LDQM
u1[16] += WE    # ~WE
u1[17] += CAS   # ~CAS
u1[18] += RAS   # ~RAS
u1[19] += CS    # ~CS
u1[37] += CKE   # CKE
u1[38] += CLK   # CLK
u1[39] += DQM   # UDQM

# Connect address pins
u1[20] += ADDR  # BS0
u1[21] += ADDR  # BS1
u1[22] += ADDR  # A10/AP
u1[23] += ADDR  # A0
u1[24] += ADDR  # A1
u1[25] += ADDR  # A2
u1[26] += ADDR  # A3
u1[29] += ADDR  # A4
u1[30] += ADDR  # A5
u1[31] += ADDR  # A6
u1[32] += ADDR  # A7
u1[33] += ADDR  # A8
u1[34] += ADDR  # A9
u1[35] += ADDR  # A11
u1[36] += ADDR  # A12

# Mark NC pin
u1[40] += NC

# Decoupling capacitors (two required for supply_vdd domain)
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
c1 = C_0805(value="100nF")  # Core VDD decoupling
c1[1] += VDD
c1[2] += GND

c2 = C_0805(value="100nF")  # VDDQ I/O decoupling
c2[1] += VDD
c2[2] += GND

ERC()
