from skidl import *

# Define nets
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

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power Connections
u1[1, 14, 27] += vdd    # VDD
u1[3, 9, 43, 49] += vdd # VDDQ
u1[28, 41, 54] += gnd   # VSS
u1[6, 12, 46, 52] += gnd # VSSQ

# Control Signals
u1[38] += clk           # CLK
u1[37] += cke           # CKE
u1[19] += cs            # CS#
u1[18] += ras           # RAS#
u1[17] += cas           # CAS#
u1[16] += we            # WE#
u1[15, 39] += dqm       # LDQM, UDQM

# Address Bus (A0-A12, BS0-BS1)
u1[23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36] += addr # A0-A12
u1[20, 21] += addr      # BS0, BS1

# Data Bus (DQ0-DQ15)
u1[2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53] += data

# Unused pins
u1[40] += NC

# Decoupling Capacitors (100nF)
# Placing caps near power pin groups
for i in range(4):
    cap = C_0805(value="100nF")
    cap[1] += vdd
    cap[2] += gnd

ERC()
