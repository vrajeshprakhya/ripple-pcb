from skidl import *

# ------------------------------------------------------------------
# Nets: power, ground, control signals
# ------------------------------------------------------------------
vdd  = Net("VDD")
gnd  = Net("GND")
clk  = Net("CLK")
cke  = Net("CKE")
cs   = Net("CS")
ras  = Net("RAS")
cas  = Net("CAS")
we   = Net("WE")
ldqm = Net("LDQM")
udqm = Net("UDQM")
bs0  = Net("BS0")
bs1  = Net("BS1")

# ------------------------------------------------------------------
# Buses: 13-bit address bus, 16-bit bidirectional data bus
# ------------------------------------------------------------------
addr_bus = Bus("ADDR", 13)
data_bus = Bus("DATA", 16)

# ------------------------------------------------------------------
# SDRAM IC: W9825G6KH (54-pin TSOP-II)
# ------------------------------------------------------------------
u1 = Part("test", "W9825G6KH", footprint="test:W9825G6KH")

# --- Power pins ---------------------------------------------------
u1[1]  += vdd    # VDD
u1[14] += vdd    # VDD
u1[27] += vdd    # VDD
u1[3]  += vdd    # VDDQ
u1[9]  += vdd    # VDDQ
u1[43] += vdd    # VDDQ
u1[49] += vdd    # VDDQ

u1[28] += gnd    # VSS
u1[41] += gnd    # VSS
u1[54] += gnd    # VSS
u1[6]  += gnd    # VSSQ
u1[12] += gnd    # VSSQ
u1[46] += gnd    # VSSQ
u1[52] += gnd    # VSSQ

# --- Control signals ----------------------------------------------
u1[38] += clk    # CLK
u1[37] += cke    # CKE
u1[19] += cs     # CS  (active low)
u1[18] += ras    # RAS (active low)
u1[17] += cas    # CAS (active low)
u1[16] += we     # WE  (active low)
u1[20] += bs0    # BS0
u1[21] += bs1    # BS1
u1[15] += ldqm   # LDQM
u1[39] += udqm   # UDQM

# --- Data bus DQ0..DQ15 -------------------------------------------
u1[2]  += data_bus[0]    # DQ0
u1[4]  += data_bus[1]    # DQ1
u1[5]  += data_bus[2]    # DQ2
u1[7]  += data_bus[3]    # DQ3
u1[8]  += data_bus[4]    # DQ4
u1[10] += data_bus[5]    # DQ5
u1[11] += data_bus[6]    # DQ6
u1[13] += data_bus[7]    # DQ7
u1[42] += data_bus[8]    # DQ8
u1[44] += data_bus[9]    # DQ9
u1[45] += data_bus[10]   # DQ10
u1[47] += data_bus[11]   # DQ11
u1[48] += data_bus[12]   # DQ12
u1[50] += data_bus[13]   # DQ13
u1[51] += data_bus[14]   # DQ14
u1[53] += data_bus[15]   # DQ15

# --- Address bus A0..A12 ------------------------------------------
u1[23] += addr_bus[0]    # A0
u1[24] += addr_bus[1]    # A1
u1[25] += addr_bus[2]    # A2
u1[26] += addr_bus[3]    # A3
u1[29] += addr_bus[4]    # A4
u1[30] += addr_bus[5]    # A5
u1[31] += addr_bus[6]    # A6
u1[32] += addr_bus[7]    # A7
u1[33] += addr_bus[8]    # A8
u1[34] += addr_bus[9]    # A9
u1[22] += addr_bus[10]   # A10 / AP
u1[35] += addr_bus[11]   # A11
u1[36] += addr_bus[12]   # A12

# --- Unused pin ---------------------------------------------------
u1[40] += NC             # NC

# ------------------------------------------------------------------
# Decoupling: 100 nF MLCC between VDD and GND (8x, distributed)
# ------------------------------------------------------------------
C_0805 = Part("test", "C", TEMPLATE, footprint="test:C_0805")

c1 = C_0805(value="100nF")
c2 = C_0805(value="100nF")
c3 = C_0805(value="100nF")
c4 = C_0805(value="100nF")
c5 = C_0805(value="100nF")
c6 = C_0805(value="100nF")
c7 = C_0805(value="100nF")
c8 = C_0805(value="100nF")

for cap in (c1, c2, c3, c4, c5, c6, c7, c8):
    cap[1] += vdd
    cap[2] += gnd

ERC()
