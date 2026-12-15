from skidl import *

# ============ Nets ============
vdd = Net("VDD")          # 3.3 V supply
gnd = Net("GND")

# Control signals
clk = Net("CLK")
cke = Net("CKE")
cs  = Net("CS")
ras = Net("RAS")
cas = Net("CAS")
we  = Net("WE")
dqm = Net("DQM")

# Bank select signals
bs0 = Net("BS0")
bs1 = Net("BS1")

# Buses
addr = Bus("ADDR", 13)    # A0..A12
data = Bus("DATA", 16)    # DQ0..DQ15

# ============ Instantiate SDRAM ============
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# --- Power pins ---
# VDD (core): 1, 14, 27
u1[1]  += vdd
u1[14] += vdd
u1[27] += vdd
# VDDQ (I/O): 3, 9, 43, 49
u1[3]  += vdd
u1[9]  += vdd
u1[43] += vdd
u1[49] += vdd
# VSS (core ground): 28, 41, 54
u1[28] += gnd
u1[41] += gnd
u1[54] += gnd
# VSSQ (I/O ground): 6, 12, 46, 52
u1[6]  += gnd
u1[12] += gnd
u1[46] += gnd
u1[52] += gnd

# --- Control pins ---
u1[16] += we     # WE  (active low)
u1[17] += cas    # CAS (active low)
u1[18] += ras    # RAS (active low)
u1[19] += cs     # CS  (active low)
u1[20] += bs0    # BS0
u1[21] += bs1    # BS1
u1[37] += cke    # CKE
u1[38] += clk    # CLK
u1[15] += dqm    # LDQM
u1[39] += dqm    # UDQM

# --- Address pins ---
u1[22] += addr[10]   # A10 / AP
u1[23] += addr[0]    # A0
u1[24] += addr[1]    # A1
u1[25] += addr[2]    # A2
u1[26] += addr[3]    # A3
u1[29] += addr[4]    # A4
u1[30] += addr[5]    # A5
u1[31] += addr[6]    # A6
u1[32] += addr[7]    # A7
u1[33] += addr[8]    # A8
u1[34] += addr[9]    # A9
u1[35] += addr[11]   # A11
u1[36] += addr[12]   # A12

# --- Data pins (16-bit bus) ---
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

# --- No-connect pin ---
u1[40] += NC

# ============ Decoupling capacitors (100 nF each) ============
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Decoupling for the three core VDD pins
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

# Decoupling for the four I/O VDDQ pins
c4 = C_0805(value="100nF")
c4[1] += vdd
c4[2] += gnd

c5 = C_0805(value="100nF")
c5[1] += vdd
c5[2] += gnd

c6 = C_0805(value="100nF")
c6[1] += vdd
c6[2] += gnd

c7 = C_0805(value="100nF")
c7[1] += vdd
c7[2] += gnd

ERC()
