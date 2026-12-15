from skidl import *

# Define Power and Ground Nets
vdd = Net("VDD")
gnd = Net("GND")

# Define Control Nets
clk = Net("CLK")
cke = Net("CKE")
cs = Net("CS")
ras = Net("RAS")
cas = Net("CAS")
we = Net("WE")
dqm = Net("DQM")

# Define Address Bus (A0-A12 + BS0-BS1 = 14 bits)
addr = [Net(f"ADDR_{i}") for i in range(14)]

# Define Data Bus (DQ0-DQ15 = 16 bits)
data = [Net(f"DATA_{i}") for i in range(16)]

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power Connections
u1[1, 14, 27] += vdd    # VDD
u1[3, 9, 43, 49] += vdd # VDDQ
u1[28, 41, 54] += gnd   # VSS
u1[6, 12, 46, 52] += gnd # VSSQ

# Control Signal Connections
u1[38] += clk           # CLK
u1[37] += cke           # CKE
u1[19] += cs            # ~CS
u1[18] += ras           # ~RAS
u1[17] += cas           # ~CAS
u1[16] += we            # ~WE
u1[15, 39] += dqm       # LDQM, UDQM

# Address Bus Connections
u1[23] += addr[0]       # A0
u1[24] += addr[1]       # A1
u1[25] += addr[2]       # A2
u1[26] += addr[3]       # A3
u1[29] += addr[4]       # A4
u1[30] += addr[5]       # A5
u1[31] += addr[6]       # A6
u1[32] += addr[7]       # A7
u1[33] += addr[8]       # A8
u1[34] += addr[9]       # A9
u1[22] += addr[10]      # A10/AP
u1[35] += addr[11]      # A11
u1[36] += addr[12]      # A12
u1[20] += addr[13]      # BS0 (mapped to addr[13])
u1[21] += addr[14] if len(addr) > 14 else Net("BS1") # BS1 (added as extra)
# Correction: BS0 and BS1 are separate from A0-A12. 
# Let's ensure BS1 is handled.
bs1 = Net("BS1")
u1[21] += bs1

# Data Bus Connections
u1[2] += data[0]        # DQ0
u1[4] += data[1]        # DQ1
u1[5] += data[2]        # DQ2
u1[7] += data[3]        # DQ3
u1[8] += data[4]        # DQ4
u1[10] += data[5]       # DQ5
u1[11] += data[6]       # DQ6
u1[13] += data[7]       # DQ7
u1[42] += data[8]       # DQ8
u1[44] += data[9]       # DQ9
u1[45] += data[10]      # DQ10
u1[47] += data[11]      # DQ11
u1[48] += data[12]      # DQ12
u1[50] += data[13]      # DQ13
u1[51] += data[14]      # DQ14
u1[53] += data[15]      # DQ15

# Unused pins
u1[40] += NC

# Decoupling Capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
for i in range(6):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

ERC()
