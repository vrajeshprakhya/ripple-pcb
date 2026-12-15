from skidl import *

# Define nets
vdd = Net("VDD")
gnd = Net("GND")
clk_net = Net("CLK")
cke_net = Net("CKE")
cs_net = Net("CS")
ras_net = Net("RAS")
cas_net = Net("CAS")
we_net = Net("WE")
dqm_net = Net("DQM")
addr_net = Net("ADDR")
data_net = Net("DATA")

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power connections
u1[1, 14, 27] += vdd    # VDD
u1[3, 9, 43, 49] += vdd # VDDQ
u1[28, 41, 54] += gnd   # VSS
u1[6, 12, 46, 52] += gnd # VSSQ

# Control signals
u1[38] += clk_net       # CLK
u1[37] += cke_net       # CKE
u1[19] += cs_net        # ~CS
u1[18] += ras_net       # ~RAS
u1[17] += cas_net       # ~CAS
u1[16] += we_net        # ~WE
u1[15, 39] += dqm_net   # LDQM, UDQM

# Address bus (A0-A12, BS0, BS1, A10/AP)
u1[23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 35, 36, 20, 21, 22] += addr_net

# Data bus (DQ0-DQ15)
u1[2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53] += data_net

# Unused pins
u1[40] += NC

# Decoupling capacitors
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")
# Providing multiple decoupling caps for VDD/VDDQ and VSS/VSSQ
for _ in range(4):
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

ERC()
