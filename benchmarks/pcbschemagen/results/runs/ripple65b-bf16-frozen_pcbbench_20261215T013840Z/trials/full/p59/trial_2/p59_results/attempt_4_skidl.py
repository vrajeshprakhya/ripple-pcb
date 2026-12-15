from skidl import *

# ---------- Nets (3.3 V SDRAM interface) ----------
vdd   = Net("VDD")
gnd   = Net("GND")
clk   = Net("CLK")
cke   = Net("CKE")
cs    = Net("CS")
ras   = Net("RAS")
cas   = Net("CAS")
we    = Net("WE")
dqm   = Net("DQM")
addr  = Net("ADDR")
data  = Net("DATA")

# ---------- SDRAM device ----------
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# --- Power: core VDD / VSS ---
u1[1]  += vdd    # VDD
u1[14] += vdd    # VDD
u1[27] += vdd    # VDD

u1[28] += gnd    # VSS
u1[41] += gnd    # VSS
u1[54] += gnd    # VSS

# --- Power: I/O VDDQ / VSSQ (same 3.3 V rail) ---
u1[3]  += vdd    # VDDQ
u1[9]  += vdd    # VDDQ
u1[43] += vdd    # VDDQ
u1[49] += vdd    # VDDQ

u1[6]  += gnd    # VSSQ
u1[12] += gnd    # VSSQ
u1[46] += gnd    # VSSQ
u1[52] += gnd    # VSSQ

# --- Control signals ---
u1[16] += we     # ~WE
u1[17] += cas    # ~CAS
u1[18] += ras    # ~RAS
u1[19] += cs     # ~CS
u1[37] += cke    # CKE
u1[38] += clk    # CLK

# --- Data mask (both byte masks share DQM) ---
u1[15] += dqm    # LDQM
u1[39] += dqm    # UDQM

# --- Address / bank-select bus ---
u1[20] += addr   # BS0
u1[21] += addr   # BS1
u1[22] += addr   # A10 / AP
u1[23] += addr   # A0
u1[24] += addr   # A1
u1[25] += addr   # A2
u1[26] += addr   # A3
u1[29] += addr   # A4
u1[30] += addr   # A5
u1[31] += addr   # A6
u1[32] += addr   # A7
u1[33] += addr   # A8
u1[34] += addr   # A9
u1[35] += addr   # A11
u1[36] += addr   # A12

# --- 16-bit data bus (bidirectional) ---
u1[2]  += data   # DQ0
u1[4]  += data   # DQ1
u1[5]  += data   # DQ2
u1[7]  += data   # DQ3
u1[8]  += data   # DQ4
u1[10] += data   # DQ5
u1[11] += data   # DQ6
u1[13] += data   # DQ7
u1[42] += data   # DQ8
u1[44] += data   # DQ9
u1[45] += data   # DQ10
u1[47] += data   # DQ11
u1[48] += data   # DQ12
u1[50] += data   # DQ13
u1[51] += data   # DQ14
u1[53] += data   # DQ15

# --- Manufacturer NC pin ---
u1[40] += NC     # NC

# ---------- Decoupling capacitors (100 nF each) ----------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

# Core VDD decoupling (3 caps for pins 1, 14, 27)
c1 = C_0805(value="100nF")
c1[1] += vdd
c1[2] += gnd

c2 = C_0805(value="100nF")
c2[1] += vdd
c2[2] += gnd

c3 = C_0805(value="100nF")
c3[1] += vdd
c3[2] += gnd

# I/O VDDQ decoupling (4 caps for pins 3, 9, 43, 49)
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
