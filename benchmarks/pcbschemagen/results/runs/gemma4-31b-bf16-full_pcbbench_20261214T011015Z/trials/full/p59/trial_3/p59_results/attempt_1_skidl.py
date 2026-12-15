from skidl import *

# Define Nets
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

# Templates
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Instantiate SDRAM
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# Power Connections
u1[1, 14, 27] += vdd    # VDD
u1[3, 9, 43, 49] += vdd # VDDQ
u1[28, 41, 54] += gnd   # VSS
u1[6, 12, 46, 52] += gnd # VSSQ

# Decoupling Capacitors (100nF for every power pin)
# VDD pins
for p in [1, 14, 27]:
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# VDDQ pins
for p in [3, 9, 43, 49]:
    c = C_0805(value="100nF")
    c[1] += vdd
    c[2] += gnd

# Control Signals
u1[38] += clk_net # CLK
u1[37] += cke_net # CKE
u1[19] += cs_net  # CS
u1[18] += ras_net # RAS
u1[17] += cas_net # CAS
u1[16] += we_net  # WE
u1[15, 39] += dqm_net # LDQM, UDQM

# Address Bus (A0-A12, BS0-BS1)
# A0:23, A1:24, A2:25, A3:26, A4:29, A5:30, A6:31, A7:32, A8:33, A9:34, A10:22, A11:35, A12:36
# BS0:20, BS1:21
addr_pins = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36, 20, 21]
for p in addr_pins:
    u1[p] += addr_net

# Data Bus (DQ0-DQ15)
# DQ0:2, DQ1:4, DQ2:5, DQ3:7, DQ4:8, DQ5:10, DQ6:11, DQ7:13, DQ8:42, DQ9:44, DQ10:45, DQ11:47, DQ12:48, DQ13:50, DQ14:51, DQ15:53
data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]
for p in data_pins:
    u1[p] += data_net

# Unused Pins
u1[40] += NC

ERC()
