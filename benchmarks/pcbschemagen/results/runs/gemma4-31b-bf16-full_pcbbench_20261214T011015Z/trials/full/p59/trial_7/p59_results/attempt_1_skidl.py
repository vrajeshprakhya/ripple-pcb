from skidl import *

# Define Power Nets
vdd = Net("VDD")
vddq = Net("VDDQ")
gnd = Net("GND")

# Define Control Nets
clk = Net("CLK")
cke = Net("CKE")
cs = Net("CS")
ras = Net("RAS")
cas = Net("CAS")
we = Net("WE")
dqm_l = Net("DQM_L")
dqm_u = Net("DQM_U")

# Define Address Bus (13 address lines + 2 bank select)
addr = [Net(f"ADDR{i}") for i in range(15)]

# Define Data Bus (16 bits)
data = [Net(f"DATA{i}") for i in range(16)]

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power Connections
u1[1, 14, 27] += vdd
u1[3, 9, 43, 49] += vddq
u1[28, 41, 54] += gnd
u1[6, 12, 46, 52] += gnd

# Control Connections
u1[38] += clk
u1[37] += cke
u1[19] += cs
u1[18] += ras
u1[17] += cas
u1[16] += we
u1[15] += dqm_l
u1[39] += dqm_u

# Address Connections
u1[23] += addr[0]
u1[24] += addr[1]
u1[25] += addr[2]
u1[26] += addr[3]
u1[29] += addr[4]
u1[30] += addr[5]
u1[31] += addr[6]
u1[32] += addr[7]
u1[33] += addr[8]
u1[34] += addr[9]
u1[22] += addr[10]
u1[35] += addr[11]
u1[36] += addr[12]
u1[20] += addr[13] # BS0
u1[21] += addr[14] # BS1

# Data Connections
u1[2] += data[0]
u1[4] += data[1]
u1[5] += data[2]
u1[7] += data[3]
u1[8] += data[4]
u1[10] += data[5]
u1[11] += data[6]
u1[13] += data[7]
u1[42] += data[8]
u1[44] += data[9]
u1[45] += data[10]
u1[47] += data[11]
u1[48] += data[12]
u1[50] += data[13]
u1[51] += data[14]
u1[53] += data[15]

# Unused pins
u1[40] += NC

# Decoupling Capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# VDD Decoupling
for _ in range(3):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# VDDQ Decoupling
for _ in range(4):
    c = C_0805(value="100nF")
    c[1] += vddq
    c[2] += gnd

ERC()
