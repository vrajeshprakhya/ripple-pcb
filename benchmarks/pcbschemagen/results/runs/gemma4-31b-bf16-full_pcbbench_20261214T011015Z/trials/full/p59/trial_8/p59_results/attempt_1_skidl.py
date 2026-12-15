from skidl import *

# Define Nets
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
u1[1, 14, 27] += vdd   # VDD
u1[3, 9, 43, 49] += vdd # VDDQ
u1[28, 41, 54] += gnd   # VSS
u1[6, 12, 46, 52] += gnd # VSSQ

# Decoupling Capacitors (100nF for each power pin)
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
u1[38] += clk
u1[37] += cke
u1[19] += cs
u1[18] += ras
u1[17] += cas
u1[16] += we
u1[15, 39] += dqm

# Address Bus (A0-A12, BS0, BS1)
# Mapping pins to the ADDR net
addr_pins = [23, 24, 25, 26, 29, 30, 31, 32, 33, 34, 22, 35, 36, 20, 21]
for p in addr_pins:
    u1[p] += addr

# Data Bus (DQ0-DQ15)
data_pins = [2, 4, 5, 7, 8, 10, 11, 13, 42, 44, 45, 47, 48, 50, 51, 53]
for p in data_pins:
    u1[p] += data

# Unused pins
u1[40] += NC

ERC()
